from django.db import models
from django.utils import timezone

# 1. KATEGORIA (np. Laptop, Monitor, Myszka)
# Dzięki temu w przyszłości łatwo przefiltrujesz "pokaż tylko laptopy"
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nazwa kategorii")
    description = models.TextField(blank=True, null=True, verbose_name="Opis")

    class Meta:
        verbose_name = "Kategoria"
        verbose_name_plural = "Kategorie"

    def __str__(self):
        return self.name

# 2. PRACOWNIK (Osoba, która otrzymuje sprzęt)
class Employee(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Imię")
    last_name = models.CharField(max_length=50, verbose_name="Nazwisko")
    email = models.EmailField(unique=True, verbose_name="Email")
    department = models.CharField(max_length=50, blank=True, verbose_name="Dział")

    class Meta:
        verbose_name = "Pracownik"
        verbose_name_plural = "Pracownicy"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# 3. SPRZĘT (Główny model)
class Asset(models.Model):
    # Statusy do wyboru - to wygląda bardzo profesjonalnie w kodzie
    STATUS_CHOICES = [
        ('AVAILABLE', 'Dostępny'),
        ('ASSIGNED', 'Wypożyczony'),
        ('BROKEN', 'W naprawie'),
    ]

    name = models.CharField(max_length=100, verbose_name="Nazwa sprzętu") # np. MacBook Pro M1
    serial_number = models.CharField(max_length=50, unique=True, verbose_name="Numer seryjny")
    
    # Relacja do Kategorii (Jeden do Wielu)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Kategoria")
    
    purchase_date = models.DateField(verbose_name="Data zakupu")
    
    # Kto aktualnie to ma? (Może być puste/null, jeśli sprzęt leży w szafie)
    assigned_to = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True, blank=True, related_name="assets", verbose_name="Przypisany do")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE', verbose_name="Status")
    
    created_at = models.DateTimeField(auto_now_add=True) # Kiedy dodano do bazy
    updated_at = models.DateTimeField(auto_now=True)     # Kiedy ostatnio edytowano

    class Meta:
        verbose_name = "Sprzęt"
        verbose_name_plural = "Sprzęt"

    def __str__(self):
        return f"{self.name} ({self.serial_number})"

# 4. HISTORIA (Logi - Twój "Killer Feature")
# To będzie zapisywać: Kto, co i kiedy miał.
class AssetHistory(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, verbose_name="Sprzęt")
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, verbose_name="Pracownik")
    
    assigned_date = models.DateField(default=timezone.now, verbose_name="Data wydania")
    return_date = models.DateField(null=True, blank=True, verbose_name="Data zwrotu")
    
    notes = models.TextField(blank=True, verbose_name="Uwagi (np. stan przy zwrocie)")

    class Meta:
        verbose_name = "Historia wypożyczenia"
        verbose_name_plural = "Historia wypożyczeń"

    def __str__(self):
        return f"{self.asset.name} - {self.employee.last_name} ({self.assigned_date})"