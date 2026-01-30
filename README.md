# IT Asset Manager 

System do zarządzania zasobami IT w firmie, umożliwiający śledzenie sprzętu, historii przypisań oraz generowanie kodów inwentaryzacyjnych QR.

##  Główne funkcjonalności

* **Ewidencja sprzętu (CRUD):** Zarządzanie cyklem życia sprzętu (zakup, przypisanie, serwis, utylizacja).
* **Historia wypożyczeń:** Pełny audyt zmian właściciela sprzętu (kto i kiedy korzystał z urządzenia).
* **Generator Kodów QR:** Dynamiczne generowanie etykiet inwentaryzacyjnych. Po zeskanowaniu telefonem, kod przenosi do karty produktu.
* **Panel Administracyjny:** Dostosowany panel Django Admin z filtrowaniem i wyszukiwaniem.

##  Technologia

* **Backend:** Python 3, Django
* **Baza danych:** SQLite3 (z możliwością łatwej migracji na PostgreSQL)
* **Frontend:** Django Templates + Bootstrap 5
* **Biblioteki:** `qrcode`, `Pillow` (przetwarzanie obrazu w pamięci RAM)

##  Jak uruchomić projekt?

1. Sklonuj repozytorium:
   ```bash
   git clone [https://github.com/TWÓJ_NICK/asset-manager.git](https://github.com/TWÓJ_NICK/asset-manager.git)
   cd asset-manager

2. Stwórz i aktywuj wirtualne środowisko:

python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

3. Zainstaluj zależności:

pip install -r requirements.txt

4. Przygotuj bazę danych:

python manage.py migrate
python manage.py createsuperuser # (Opcjonalnie: stwórz admina)

5. Uruchom serwer:

python manage.py runserver



Note: Secret key is exposed for educational/demo purposes. In production, strictly use environment variables.









