import os
import sys
import django
from PIL import Image, ImageDraw

# 1. Django muhitini to'g'ri ulash
sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Kafe.settings')
django.setup()

# 2. Modelni import qilish
from menu.models import category

# 3. Rasmlar saqlanadigan joy (ichkiPapka/images/categories)
TARGET_DIR = os.path.join(os.getcwd(), 'images', 'categories')
os.makedirs(TARGET_DIR, exist_ok=True)

print("Kategoriyalar tekshirilmoqda va rasmlar yaratilmoqda...\n")

categories = category.objects.all()

if not categories.exists():
    print("Bazada hech qanday kategoriya topilmadi!")
else:
    created_count = 0
    for cat in categories:
        if cat.image:
            file_name = os.path.basename(cat.image.name)
            file_path = os.path.join(TARGET_DIR, file_name)

            if not os.path.exists(file_path):
                # Chiroyli to'q sariq fonli rasm
                img = Image.new('RGB', (400, 400), color=(230, 126, 34))
                d = ImageDraw.Draw(img)

                # Kategoriya nomini yozish
                d.text((30, 180), f"{cat.name.upper()}", fill=(255, 255, 255))

                img.save(file_path)
                print(f"[+] Rasm yaratildi: {file_name} -> ({cat.name})")
                created_count += 1
            else:
                print(f"[-] Fayl allaqachon bor: {file_name}")

    print(f"\nTugadi! Jami {created_count} ta yangi rasm yaratildi.")