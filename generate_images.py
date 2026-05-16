from PIL import Image, ImageDraw, ImageFont
import os


def create_placeholder(name, color, text, secondary_color=None):
    img = Image.new('RGB', (400, 400), color)
    draw = ImageDraw.Draw(img)

    # Градиентный фон
    if secondary_color:
        for i in range(400):
            r = int(int(color[1:3], 16) + (int(secondary_color[1:3], 16) - int(color[1:3], 16)) * i / 400)
            g = int(int(color[3:5], 16) + (int(secondary_color[3:5], 16) - int(color[3:5], 16)) * i / 400)
            b = int(int(color[5:7], 16) + (int(secondary_color[5:7], 16) - int(color[5:7], 16)) * i / 400)
            draw.line([(0, i), (400, i)], fill=(r, g, b))

    # Декоративный круг
    draw.ellipse([120, 70, 280, 230], fill=(255, 255, 255, 30), outline=(255, 255, 255, 50))

    # Декоративные линии
    for i in range(0, 400, 30):
        draw.line([(i, 0), (i, 400)], fill=(255, 255, 255, 15), width=1)

    # Текст
    try:
        font_large = ImageFont.truetype("arial.ttf", 35)
        font_small = ImageFont.truetype("arial.ttf", 18)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # Основной текст с тенью
    text_bbox = draw.textbbox((0, 0), text, font=font_large)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    x = (400 - text_width) / 2
    y = (400 - text_height) / 2 - 20

    draw.text((x + 2, y + 2), text, fill=(0, 0, 0, 80), font=font_large)
    draw.text((x, y), text, fill='white', font=font_large)

    # Подпись
    sub_text = "ENERGY DRINK"
    sub_bbox = draw.textbbox((0, 0), sub_text, font=font_small)
    sub_width = sub_bbox[2] - sub_bbox[0]
    sub_x = (400 - sub_width) / 2
    draw.text((sub_x, y + text_height + 10), sub_text, fill=(255, 255, 255, 120), font=font_small)

    os.makedirs('static/images', exist_ok=True)
    img.save(f'static/images/{name}')
    print(f'Created {name}')


# 19 напитков
drinks = [
    ('redbull.jpg', '#E74C3C', 'Red Bull', '#C0392B'),
    ('monster.jpg', '#2ECC71', 'Monster', '#27AE60'),
    ('burn.jpg', '#F39C12', 'Burn', '#E67E22'),
    ('adrenaline.jpg', '#9B59B6', 'Adrenaline', '#8E44AD'),
    ('gorilla.jpg', '#1ABC9C', 'Gorilla', '#16A085'),
    ('eon.jpg', '#E67E22', 'E-ON', '#D35400'),
    ('flash.jpg', '#3498DB', 'Flash Up', '#2980B9'),
    ('nature.jpg', '#27AE60', 'Nature Boost', '#229954'),
    ('rockstar.jpg', '#E91E63', 'Rockstar', '#C2185B'),
    ('driveme.jpg', '#00BCD4', 'Drive Me', '#0097A7'),
    ('tornado.jpg', '#FF5722', 'Tornado', '#E64A19'),
    ('genesis.jpg', '#9C27B0', 'Genesis', '#7B1FA2'),
    ('hell.jpg', '#F44336', 'Hell Energy', '#D32F2F'),
    ('volt.jpg', '#FFEB3B', 'Volt Energy', '#FBC02D'),
    ('greenday.jpg', '#4CAF50', 'GreenDay', '#388E3C'),
    ('blackhole.jpg', '#212121', 'Black Hole', '#000000'),
    ('ozverin.jpg', '#8D6E63', 'Ozverin', '#6D4C41'),
    ('lit.jpg', '#FF6F00', 'Lit Energy', '#E65100'),
    ('baikal.jpg', '#00695C', 'Baikal', '#004D40'),
]

print("Создание изображений для 19 энергетиков...")
for filename, color, text, secondary in drinks:
    create_placeholder(filename, color, text, secondary)

print(f"\nСоздано {len(drinks)} изображений в папке static/images/")
print("Запустите приложение: python app.py")