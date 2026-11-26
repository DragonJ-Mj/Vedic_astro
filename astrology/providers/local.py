from __future__ import annotations

from datetime import datetime

from .. import ephem
from .base import AstrologyProvider, ProviderError, Raw


class LocalSwissProvider(AstrologyProvider):
    """Swiss Ephemeris running on this machine. Offline, free, no API key."""
    name = "local"

    def raw_positions(self, when_utc: datetime, lat: float, lon: float) -> tuple[Raw, float]:
        if not ephem.available():
            raise ProviderError("pyswisseph is not installed. Run: pip install pyswisseph")
        try:
            raw = ephem.sidereal_positions(when_utc, self.settings.ayanamsa, self.settings.node)
            asc = ephem.sidereal_ascendant(when_utc, lat, lon, self.settings.ayanamsa)
        except Exception as exc:  # swisseph raises generic exceptions
            raise ProviderError(f"Swiss Ephemeris calculation failed: {exc}") from exc
        return raw, asc
