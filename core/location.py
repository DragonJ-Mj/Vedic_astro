"""Birth city -> latitude, longitude, IANA timezone.

Order: built-in table of major Indian cities (works offline) -> geopy/Nominatim (online) +
timezonefinder. The timezone is only a NAME; the historical UTC offset for the actual birth
date is applied later by zoneinfo (see BirthDetails.local_dt)."""
from __future__ import annotations

from dataclasses import dataclass

import config

IST = "Asia/Kolkata"
OFFLINE = {
    "pune": ("Pune, Maharashtra, India", 18.5204, 73.8567), "pimpri": ("Pimpri-Chinchwad, Maharashtra, India", 18.6298, 73.7997),
    "pimpri chinchwad": ("Pimpri-Chinchwad, Maharashtra, India", 18.6298, 73.7997),
    "mumbai": ("Mumbai, Maharashtra, India", 19.0760, 72.8777), "nagpur": ("Nagpur, Maharashtra, India", 21.1458, 79.0882),
    "nashik": ("Nashik, Maharashtra, India", 19.9975, 73.7898), "indore": ("Indore, Madhya Pradesh, India", 22.7196, 75.8577),
    "bhopal": ("Bhopal, Madhya Pradesh, India", 23.2599, 77.4126), "jabalpur": ("Jabalpur, Madhya Pradesh, India", 23.1815, 79.9864),
    "delhi": ("New Delhi, India", 28.6139, 77.2090), "new delhi": ("New Delhi, India", 28.6139, 77.2090),
    "kolkata": ("Kolkata, West Bengal, India", 22.5726, 88.3639), "chennai": ("Chennai, Tamil Nadu, India", 13.0827, 80.2707),
    "bengaluru": ("Bengaluru, Karnataka, India", 12.9716, 77.5946), "bangalore": ("Bengaluru, Karnataka, India", 12.9716, 77.5946),
    "hyderabad": ("Hyderabad, Telangana, India", 17.3850, 78.4867), "ahmedabad": ("Ahmedabad, Gujarat, India", 23.0225, 72.5714),
    "surat": ("Surat, Gujarat, India", 21.1702, 72.8311), "jaipur": ("Jaipur, Rajasthan, India", 26.9124, 75.7873),
    "lucknow": ("Lucknow, Uttar Pradesh, India", 26.8467, 80.9462), "kanpur": ("Kanpur, Uttar Pradesh, India", 26.4499, 80.3319),
    "varanasi": ("Varanasi, Uttar Pradesh, India", 25.3176, 82.9739), "patna": ("Patna, Bihar, India", 25.5941, 85.1376),
    "chandigarh": ("Chandigarh, India", 30.7333, 76.7794), "amritsar": ("Amritsar, Punjab, India", 31.6340, 74.8723),
    "kochi": ("Kochi, Kerala, India", 9.9312, 76.2673), "thiruvananthapuram": ("Thiruvananthapuram, Kerala, India", 8.5241, 76.9366),
    "bhubaneswar": ("Bhubaneswar, Odisha, India", 20.2961, 85.8245), "guwahati": ("Guwahati, Assam, India", 26.1445, 91.7362),
    "ranchi": ("Ranchi, Jharkhand, India", 23.3441, 85.3096), "raipur": ("Raipur, Chhattisgarh, India", 21.2514, 81.6296),
    "dehradun": ("Dehradun, Uttarakhand, India", 30.3165, 78.0322), "goa": ("Panaji, Goa, India", 15.4909, 73.8278),
}


class LocationError(Exception):
    pass


@dataclass
class Place:
    label: str
    lat: float
    lon: float
    tz: str


def resolve(query: str) -> Place:
    key = " ".join(query.lower().replace(",", " ").split())
    for k in (key, key.split(" ")[0]):
        if k in OFFLINE:
            label, lat, lon = OFFLINE[k]
            return Place(label, lat, lon, IST)
    try:
        from geopy.geocoders import Nominatim
        from timezonefinder import TimezoneFinder
        loc = Nominatim(user_agent=config.GEOCODER_USER_AGENT, timeout=10).geocode(query)
        if loc is None:
            raise LocationError(f"Could not find '{query}'. Try 'City, State, Country' or enter coordinates manually.")
        tz = TimezoneFinder().timezone_at(lat=loc.latitude, lng=loc.longitude)
        if not tz:
            raise LocationError("Found the place but not its timezone; enter coordinates + timezone manually.")
        return Place(loc.address, loc.latitude, loc.longitude, tz)
    except LocationError:
        raise
    except Exception as exc:
        raise LocationError(f"Online lookup failed ({exc.__class__.__name__}). Check your internet, "
                            "or enter 'lat, lon, timezone' manually.") from exc
