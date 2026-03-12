import numpy as np
from PIL import Image, ImageDraw

WIDTH = 1280
HEIGHT = 800

def create_litho_test():
    img = Image.new('L', (WIDTH, HEIGHT), 0) 
    draw = ImageDraw.Draw(img)
    
    cursor_y = 50
    
    # Test 1: 10px Line (y to y+9 = 10 pixels total)
    draw.rectangle([100, cursor_y, 1100, cursor_y + 9], fill=255)
    draw.text((50, cursor_y), "10px", fill=255)
    cursor_y += 50

    # Test 2: 4px Line (y to y+3 = 4 pixels total)
    draw.rectangle([100, cursor_y, 1100, cursor_y + 3], fill=255)
    draw.text((50, cursor_y), "4px", fill=255)
    cursor_y += 50
    
    # Test 3: 2px Line (y to y+1 = 2 pixels total)
    draw.rectangle([100, cursor_y, 1100, cursor_y + 1], fill=255)
    draw.text((50, cursor_y), "2px", fill=255)
    cursor_y += 50

    # Test 4: The TRUE 1px Line (y to y = 1 pixel total)
    draw.rectangle([100, cursor_y, 1100, cursor_y], fill=255)
    draw.text((50, cursor_y), "1px", fill=255)
    
    return img

if __name__ == "__main__":
    img = create_litho_test()
    img.save("litho_test_pattern_fixed.png")
    print("Saved: litho_test_pattern_fixed.png")
