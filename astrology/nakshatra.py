from .constants import DASHA_ORDER, NAKSHATRAS, NAK_SPAN, PADA_SPAN, SIGNS


def nakshatra_of(lon: float) -> tuple[int, int]:
    """Return (nakshatra index 0..26, pada 1..4)."""
    lon %= 360
    return int(lon // NAK_SPAN), int((lon % NAK_SPAN) // PADA_SPAN) + 1


def nakshatra_lord(idx: int) -> str:
    return DASHA_ORDER[idx % 9]


def describe(lon: float) -> str:
    idx, pada = nakshatra_of(lon)
    return f"{NAKSHATRAS[idx][0]} (pada {pada}), ruled by {nakshatra_lord(idx)}"


def format_longitude(lon: float) -> str:
    lon %= 360
    sign = int(lon // 30)
    d = lon % 30
    deg = int(d)
    mins = int((d - deg) * 60)
    secs = int(round(((d - deg) * 60 - mins) * 60))
    if secs == 60:
        secs, mins = 0, mins + 1
    if mins == 60:
        mins, deg = 0, deg + 1
    return f"{deg:02d}° {mins:02d}' {secs:02d}\" {SIGNS[sign][0]}"


def dms_in_sign(lon: float) -> str:
    d = lon % 30
    deg = int(d)
    mins = int((d - deg) * 60)
    secs = int(round(((d - deg) * 60 - mins) * 60))
    if secs == 60:
        secs, mins = 0, mins + 1
    if mins == 60:
        mins, deg = 0, deg + 1
    return f"{deg:02d}°{mins:02d}'{secs:02d}\""
