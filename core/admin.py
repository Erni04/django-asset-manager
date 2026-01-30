from django.contrib import admin
from .models import Category, Employee, Asset, AssetHistory

# Rejestracja prostych modeli
admin.site.register(Category)
admin.site.register(Employee)
admin.site.register(AssetHistory)

# Konfiguracja zaawansowana dla Sprzętu (Asset)
@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    # Co widać w tabelce (kolumny)
    list_display = ['name', 'category', 'status', 'assigned_to', 'purchase_date']
    
    # Pasek filtrów po prawej stronie
    list_filter = ['status', 'category']
    
    # Pasek wyszukiwania na górze
    search_fields = ['name', 'serial_number']