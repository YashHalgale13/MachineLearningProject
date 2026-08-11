"""
Generate sample clothing images for the dataset.
Run this once to create placeholder images for testing.
"""

import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np


def create_sample_images():
    """Create simple placeholder images for each clothing item."""
    
    dataset_folder = 'static/dataset'
    os.makedirs(dataset_folder, exist_ok=True)
    
    # Define items with colors and emojis
    items = {
        # Shirts
        'shirt_1.jpg': ('Blue Cotton T-Shirt', (70, 130, 180), '👕'),
        'shirt_2.jpg': ('White Polo Shirt', (255, 255, 255), '👕'),
        'shirt_3.jpg': ('Black Casual Shirt', (30, 30, 30), '👕'),
        'shirt_4.jpg': ('Red Formal Shirt', (220, 20, 60), '👔'),
        'shirt_5.jpg': ('Gray Henley', (128, 128, 128), '👕'),
        'shirt_6.jpg': ('Navy Blue Dress Shirt', (0, 51, 102), '👔'),
        
        # Pants
        'pants_1.jpg': ('Blue Jeans', (40, 80, 150), '👖'),
        'pants_2.jpg': ('Black Trousers', (20, 20, 20), '👖'),
        'pants_3.jpg': ('Khaki Chinos', (210, 180, 140), '👖'),
        'pants_4.jpg': ('Dark Denim', (25, 50, 100), '👖'),
        'pants_5.jpg': ('Gray Slacks', (105, 105, 105), '👖'),
        'pants_6.jpg': ('Beige Chinos', (222, 194, 125), '👖'),
        
        # Shoes
        'shoes_1.jpg': ('White Sneakers', (245, 245, 245), '👟'),
        'shoes_2.jpg': ('Black Formal Shoes', (25, 25, 25), '👞'),
        'shoes_3.jpg': ('Brown Casual Shoes', (139, 90, 43), '👟'),
        'shoes_4.jpg': ('Black Oxfords', (30, 30, 30), '👞'),
        'shoes_5.jpg': ('White Leather Shoes', (250, 250, 250), '👟'),
        'shoes_6.jpg': ('Brown Loafers', (160, 120, 80), '👞'),
        
        # Belts
        'belt_1.jpg': ('Black Leather Belt', (20, 20, 20), '⌛'),
        'belt_2.jpg': ('Brown Leather Belt', (139, 69, 19), '⌛'),
        'belt_3.jpg': ('Gray Fabric Belt', (120, 120, 120), '⌛'),
        'belt_4.jpg': ('Navy Belt', (0, 51, 102), '⌛'),
        
        # Bags
        'bag_1.jpg': ('Black Shoulder Bag', (25, 25, 25), '👜'),
        'bag_2.jpg': ('Brown Leather Messenger', (101, 67, 33), '👜'),
        'bag_3.jpg': ('Blue Backpack', (65, 105, 225), '🎒'),
        'bag_4.jpg': ('Black Briefcase', (20, 20, 20), '💼'),
        
        # Accessories
        'acc_1.jpg': ('Silver Watch', (192, 192, 192), '⌚'),
        'acc_2.jpg': ('Black Sunglasses', (25, 25, 25), '😎'),
        'acc_3.jpg': ('White Baseball Cap', (245, 245, 245), '🧢'),
        'acc_4.jpg': ('Black Leather Wallet', (20, 20, 20), '💳'),
        'acc_5.jpg': ('Gray Scarf', (128, 128, 128), '🧣'),
        'acc_6.jpg': ('Gold Ring', (255, 215, 0), '💍'),
    }
    
    print("🎨 Generating sample clothing images...")
    print("=" * 50)
    
    for filename, (name, color, emoji) in items.items():
        filepath = os.path.join(dataset_folder, filename)
        
        # Create image with gradient background
        img_array = np.zeros((224, 224, 3), dtype=np.uint8)
        
        # Add color gradient with more styling
        for i in range(224):
            ratio = i / 224
            img_array[i, :] = tuple(int(c * (1 - ratio * 0.6)) for c in color)
        
        img = Image.fromarray(img_array)
        draw = ImageDraw.Draw(img)
        
        # Add emoji in center
        try:
            draw.text((112, 90), emoji, fill=(255, 255, 255), anchor='mm')
        except:
            pass
        
        # Add item name
        try:
            draw.text((112, 160), name, fill=(255, 255, 255), anchor='mm')
        except:
            pass
        
        # Add decorative border
        draw.rectangle([(10, 10), (213, 213)], outline=(255, 255, 255), width=2)
        
        img.save(filepath, 'JPEG', quality=95)
        
        category = filename.split('_')[0]
        print(f"✓ {filename:20} ({name})")
    
    print("=" * 50)
    print(f"✅ Created {len(items)} sample images successfully!")
    print(f"📁 Location: {os.path.abspath(dataset_folder)}")
    print("\n📊 Categories created:")
    print("   • 6 Shirts")
    print("   • 6 Pants")
    print("   • 6 Shoes")
    print("   • 4 Belts")
    print("   • 4 Bags")
    print("   • 6 Accessories")
    print("   ─────────────")
    print("   Total: 32 items")


if __name__ == '__main__':
    create_sample_images()
