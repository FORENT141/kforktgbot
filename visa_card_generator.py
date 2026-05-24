from PIL import Image, ImageDraw, ImageFont
import random

def generate_visa_card(output_file="visa_card.png", card_number=None, holder_name=None, expiry=None):
    """Генерирует изображение банковской карты Visa"""
    
    # Размеры карты
    width, height = 400, 250
    
    # Создаем изображение
    img = Image.new('RGB', (width, height), color='#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Градиентный фон
    for y in range(height):
        color = int(26 + (y / height) * (30 - 26))
        draw.rectangle([(0, y), (width, y)], fill=(color, color + 10, color + 20))
    
    # Чип (золотой прямоугольник)
    chip_x, chip_y = 30, 50
    draw.rectangle([chip_x, chip_y, chip_x + 50, chip_y + 40], 
                    fill='#ffd700', outline='#cc8800', width=2)
    # Линии на чипе
    draw.line([(chip_x + 5, chip_y + 20), (chip_x + 45, chip_y + 20)], 
              fill='#cc8800', width=1)
    draw.line([(chip_x + 25, chip_y + 5), (chip_x + 25, chip_y + 35)], 
              fill='#cc8800', width=1)
    
    # Логотип Visa
    try:
        # Пытаемся использовать шрифт, если есть
        font_large = ImageFont.truetype("arial.ttf", 36)
        font_medium = ImageFont.truetype("arial.ttf", 18)
        font_small = ImageFont.truetype("arial.ttf", 12)
    except:
        # Если шрифт не найден, используем стандартный
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()
    
    # VISA логотип
    draw.text((width - 100, 30), "VISA", fill='white', font=font_large)
    
    # Номер карты
    if card_number:
        number = card_number
    else:
        # Генерируем случайный номер (для примера)
        number = "4" + "".join([str(random.randint(0, 9)) for _ in range(15)])
        # Форматируем номер
        number = " ".join([number[i:i+4] for i in range(0, len(number), 4)])
    
    draw.text((30, 110), number, fill='white', font=font_medium)
    
    # Имя владельца
    if holder_name:
        name = holder_name.upper()
    else:
        name = "CARD HOLDER"
    
    draw.text((30, 180), name, fill='white', font=font_small)
    
    # Срок действия
    if expiry:
        exp = expiry
    else:
        exp = "12/28"
    
    draw.text((width - 80, 180), exp, fill='white', font=font_small)
    
    # CVV
    cvv = str(random.randint(100, 999))
    draw.text((width - 50, 210), cvv, fill='white', font=font_small)
    
    # Сохраняем изображение
    img.save(output_file)
    print(f"Карта сохранена в {output_file}")
    
    return output_file

if __name__ == "__main__":
    # Генерируем карту с данными по умолчанию
    generate_visa_card()
    
    # Генерируем карту с кастомными данными
    generate_visa_card(
        output_file="custom_visa_card.png",
        card_number="4532 1234 5678 9012",
        holder_name="IVAN IVANOV",
        expiry="12/28"
    )
