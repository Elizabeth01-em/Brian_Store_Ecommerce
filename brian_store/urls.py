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


# Customize default admin site to require login
class SecureAdminSite(admin.AdminSite):
    """Admin site that requires user to be staff/superuser"""
    site_header = "Brian Store Administration"
    site_title = "Admin"
    index_title = "Dashboard"

    def has_permission(self, request):
        """Require user to be authenticated and staff"""
        return request.user.is_active and request.user.is_staff


# Replace default admin site with secure version
admin.site = SecureAdminSite()

# Re-register all models with the custom admin site
from store.admin import CategoryAdmin, ProductAdmin, OrderAdmin, OrderMessageAdmin
from store.models import Category, Product, Order, OrderMessage
from django.contrib.auth.models import User, Group

admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(OrderMessage, OrderMessageAdmin)
admin.site.register(User)
admin.site.register(Group)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("store.urls")),
    path("accounts/", include("django.contrib.auth.urls")),
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
