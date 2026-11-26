from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime

from ..models import BirthDetails, Chart, Settings

Raw = dict[str, tuple[float, float]]   # planet -> (sidereal longitude, speed deg/day)


class ProviderError(Exception):
    """Raised for any provider failure (network, auth, bad response). The UI offers a retry."""


class AstrologyProvider(ABC):
    name = "base"

    def __init__(self, settings: Settings):
        self.settings = settings

    @abstractmethod
    def raw_positions(self, when_utc: datetime, lat: float, lon: float) -> tuple[Raw, float]:
        """Return ({planet: (longitude, speed)}, ascendant_longitude) for the instant/place."""

    def calculate_chart(self, birth: BirthDetails) -> Chart:
        from ..chart_builder import build_chart
        raw, asc = self.raw_positions(birth.utc_dt(), birth.lat, birth.lon)
        return build_chart(birth, raw, asc, self.settings, self.name)

    def transit_positions(self, when_utc: datetime, lat: float, lon: float):
        from ..chart_builder import positions_at
        raw, _ = self.raw_positions(when_utc, lat, lon)
        return positions_at(raw)
