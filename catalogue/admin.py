from django.contrib import admin

from .models import NutzenOption, NutzungsberechtigtOption, ProductRequest, Software


@admin.register(NutzenOption)
class NutzenOptionAdmin(admin.ModelAdmin):
    list_display = ['label', 'key']


@admin.register(NutzungsberechtigtOption)
class NutzungsberechtigtOptionAdmin(admin.ModelAdmin):
    list_display = ['label', 'key']


@admin.register(Software)
class SoftwareAdmin(admin.ModelAdmin):
    list_display = ['name', 'hersteller', 'nutzen_display', 'nutzungsberechtigt_display', 'link']
    list_filter = ['nutzen', 'nutzungsberechtigt']
    search_fields = ['name', 'hersteller', 'beschreibung']
    filter_horizontal = ['nutzen', 'nutzungsberechtigt']

    @admin.display(description='Nutzen')
    def nutzen_display(self, obj):
        return ', '.join(o.label for o in obj.nutzen.all())

    @admin.display(description='Nutzungsberechtigt')
    def nutzungsberechtigt_display(self, obj):
        return ', '.join(o.label for o in obj.nutzungsberechtigt.all())


@admin.register(ProductRequest)
class ProductRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'anzahl', 'zuletzt_angefragt']
    readonly_fields = ['name', 'anzahl', 'zuletzt_angefragt']
    ordering = ['-anzahl']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
