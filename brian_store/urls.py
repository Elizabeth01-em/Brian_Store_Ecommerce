"""
URL configuration for brian_store project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings  # Import settings
from django.conf.urls.static import static  # Import static
from django.views.generic import RedirectView  # For redirecting admin login
from django.contrib.auth.decorators import login_required  # For protecting admin


# Custom Admin Site with Login Protection
class SecureAdminSite(admin.AdminSite):
    """Admin site that requires login"""
    site_header = "Brian Store Administration"
    site_title = "Admin"
    index_title = "Dashboard"

    def has_permission(self, request):
        """Require user to be authenticated and staff"""
        return request.user.is_active and request.user.is_staff


# Create custom admin site
secure_admin_site = SecureAdminSite(name='secure_admin')

# Copy all registered models to new admin site
for model, admin_class in admin.site._registry.items():
    secure_admin_site.register(model, type(admin_class))

urlpatterns = [
    # Redirect /admin/login/ to /accounts/login/
    path("admin/login/", RedirectView.as_view(url="/accounts/login/", permanent=True)),
    path("admin/", secure_admin_site.urls),
    path("", include("store.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
