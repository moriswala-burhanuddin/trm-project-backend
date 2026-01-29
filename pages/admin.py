from django.contrib import admin
from .models import HomePage, AboutPage

@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Prevent creating more than one HomePage instance
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)
