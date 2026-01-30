from django.shortcuts import render, get_object_or_404
from .models import Asset

# Importy do obsługi QR kodów
import qrcode
from io import BytesIO
import base64

def asset_list(request):
    assets = Asset.objects.all()
    return render(request, 'core/asset_list.html', {'assets': assets})

def asset_detail(request, pk):
    asset = get_object_or_404(Asset, pk=pk)

    # 1. Budujemy pełny adres URL do tego sprzętu (np. http://127.0.0.1:8000/asset/1/)
    # Dzięki temu kod zadziała nawet jak wrzucisz aplikację na serwer z inną domeną.
    context_url = request.build_absolute_uri()

    # 2. Generujemy QR Code
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=5
    )
    qr.add_data(context_url)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')

    # 3. Zapisujemy obrazek do bufora pamięci (zamiast na dysk)
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    
    # 4. Zamieniamy obrazek na ciąg znaków (Base64), żeby wysłać go do HTML
    img_str = base64.b64encode(buffer.getvalue()).decode()



    return render(request, 'core/asset_detail.html', {
        'asset': asset,
        'qr_code': img_str # Przekazujemy gotowy kod do szablonu
    })