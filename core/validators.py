from __future__ import annotations

import re
from datetime import date, datetime


class ValidationError(ValueError):
    pass


def parse_name(raw: str) -> str:
    name = " ".join(raw.split())
    if not name:
        raise ValidationError("Name cannot be empty.")
    if len(name) > 60:
        raise ValidationError("Name is too long (max 60 characters).")
    if not re.fullmatch(r"[^\W\d_][\w .'\-]*", name, flags=re.UNICODE):
        raise ValidationError("Name may contain letters, spaces, dots, hyphens and apostrophes only.")
    return name


def parse_date(raw: str) -> date:
    raw = raw.strip().replace("-", "/").replace(".", "/")
    try:
        d = datetime.strptime(raw, "%d/%m/%Y").date()
    except ValueError:
        raise ValidationError("Use DD/MM/YYYY, e.g. 13/01/2001.")
    if d > date.today():
        raise ValidationError("Date of birth cannot be in the future.")
    if d.year < 1900:
        raise ValidationError("Years before 1900 are not supported (timezone data is unreliable).")
    return d


def parse_time(raw: str) -> str:
    """Accepts '10:30 AM', '10:30AM', '22:15' and returns 24h 'HH:MM'."""
    s = raw.strip().upper().replace(".", "")
    for fmt in ("%I:%M %p", "%I:%M%p", "%H:%M", "%I %p"):
        try:
            return datetime.strptime(s, fmt).strftime("%H:%M")
        except ValueError:
            continue
    raise ValidationError("Use HH:MM AM/PM (e.g. 10:30 AM) or 24-hour HH:MM.")


def parse_accuracy(raw: str) -> str:
    m = {"1": "exact", "e": "exact", "exact": "exact", "2": "approximate", "a": "approximate",
         "approximate": "approximate", "3": "unknown", "u": "unknown", "unknown": "unknown"}
    try:
        return m[raw.strip().lower()]
    except KeyError:
        raise ValidationError("Choose 1 (exact), 2 (approximate) or 3 (unknown).")


def parse_latlon_tz(raw: str) -> tuple[float, float, str]:
    """Manual fallback: 'lat, lon, Area/City' e.g. '18.52, 73.86, Asia/Kolkata'."""
    from zoneinfo import ZoneInfo
    try:
        lat_s, lon_s, tz = [x.strip() for x in raw.split(",")]
        lat, lon = float(lat_s), float(lon_s)
        ZoneInfo(tz)
    except Exception:
        raise ValidationError("Use: latitude, longitude, timezone  (e.g. 18.52, 73.86, Asia/Kolkata)")
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise ValidationError("Latitude must be -90..90 and longitude -180..180.")
    return lat, lon, tz
