from ..models import Settings
from .base import AstrologyProvider, ProviderError
from .local import LocalSwissProvider
from .prokerala import ProkeralaProvider

PROVIDERS = {"local": LocalSwissProvider, "prokerala": ProkeralaProvider}


def get_provider(settings: Settings) -> AstrologyProvider:
    try:
        return PROVIDERS[settings.provider](settings)
    except KeyError:
        raise ProviderError(f"Unknown provider '{settings.provider}'. Options: {', '.join(PROVIDERS)}")
