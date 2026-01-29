from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework.routers import DefaultRouter

from products.views import BrandViewSet, CategoryViewSet, ProductViewSet
from pages.views import HomePageViewSet, AboutPageViewSet
from leads.views import ContactInquiryViewSet, WholesaleInquiryViewSet

# Create a router and register our viewsets with it.
router = DefaultRouter()
router.register(r'brands', BrandViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'home-page', HomePageViewSet)
router.register(r'about-page', AboutPageViewSet)
router.register(r'contact-inquiry', ContactInquiryViewSet)
router.register(r'wholesale-inquiry', WholesaleInquiryViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
