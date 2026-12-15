from .models import Service


def nav_services(request):
    """Services shown in the header dropdown on every page."""
    return {"nav_services": Service.objects.filter(is_active=True)}
