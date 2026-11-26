"""Prokerala Astrology API provider (https://api.prokerala.com/docs).

Only the planet-position endpoint is used: Prokerala supplies sidereal longitudes + the
ascendant, and the shared chart_builder derives everything else. That keeps the results
comparable with the local engine (see Settings > Compare providers).

NOTE: written against Prokerala's public docs but NOT verified against a live account.
Run `python main.py` -> Settings -> Test provider with your credentials before relying on it.
If a field name differs, only PlanetEntry / _parse() below need adjusting.
"""
from __future__ import annotations

import time
from datetime import datetime, timezone

import httpx
from pydantic import BaseModel, ValidationError

import config
from .base import AstrologyProvider, ProviderError, Raw

TOKEN_URL = "https://api.prokerala.com/token"
API_URL = "https://api.prokerala.com/v2/astrology/planet-position"
AYANAMSA_IDS = {"lahiri": 1, "raman": 3, "krishnamurti": 5}


class PlanetEntry(BaseModel):
    name: str
    longitude: float
    is_retrograde: bool = False


class PlanetPositionData(BaseModel):
    planet_position: list[PlanetEntry]


class PlanetPositionResponse(BaseModel):
    status: str = "ok"
    data: PlanetPositionData


class ProkeralaProvider(AstrologyProvider):
    name = "prokerala"
    _token: str | None = None
    _token_expiry: float = 0.0

    def _get_token(self) -> str:
        if self._token and time.time() < self._token_expiry - 30:
            return self._token
        if not (config.PROKERALA_CLIENT_ID and config.PROKERALA_CLIENT_SECRET):
            raise ProviderError("Prokerala credentials missing. Set PROKERALA_CLIENT_ID and "
                                "PROKERALA_CLIENT_SECRET in .env")
        try:
            r = httpx.post(TOKEN_URL, timeout=20, data={
                "grant_type": "client_credentials",
                "client_id": config.PROKERALA_CLIENT_ID,
                "client_secret": config.PROKERALA_CLIENT_SECRET})
            r.raise_for_status()
            body = r.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise ProviderError(f"Prokerala authentication failed: {exc}") from exc
        ProkeralaProvider._token = body["access_token"]
        ProkeralaProvider._token_expiry = time.time() + int(body.get("expires_in", 3600))
        return self._token

    def raw_positions(self, when_utc: datetime, lat: float, lon: float) -> tuple[Raw, float]:
        params = {
            "ayanamsa": AYANAMSA_IDS.get(self.settings.ayanamsa, 1),
            "coordinates": f"{lat:.5f},{lon:.5f}",
            "datetime": when_utc.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00"),
        }
        try:
            r = httpx.get(API_URL, params=params, timeout=30,
                          headers={"Authorization": f"Bearer {self._get_token()}"})
            r.raise_for_status()
            parsed = PlanetPositionResponse.model_validate(r.json())
        except httpx.HTTPStatusError as exc:
            raise ProviderError(f"Prokerala returned HTTP {exc.response.status_code}: "
                                f"{exc.response.text[:200]}") from exc
        except (httpx.HTTPError, ValidationError, ValueError) as exc:
            raise ProviderError(f"Prokerala request/response problem: {exc}") from exc
        return self._parse(parsed)

    @staticmethod
    def _parse(parsed: PlanetPositionResponse) -> tuple[Raw, float]:
        by_name = {e.name.lower(): e for e in parsed.data.planet_position}
        raw: Raw = {}
        for planet in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"):
            entry = by_name.get(planet.lower())
            if entry is None:
                raise ProviderError(f"Prokerala response is missing {planet}; not inventing a value.")
            # The API reports a retrograde flag but not the daily speed; use a nominal signed speed.
            raw[planet] = (entry.longitude % 360, -1.0 if entry.is_retrograde else 1.0)
        asc = by_name.get("ascendant")
        if asc is None:
            raise ProviderError("Prokerala response has no Ascendant entry.")
        return raw, asc.longitude % 360
