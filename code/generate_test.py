import numpy as np
from PIL import Image

# NEC V300WG Native Resolution
WIDTH = 1280
HEIGHT = 800

def create_checkerboard(width, height, pixel_size=1):
    # Create a grid of coordinates
    # y lines (rows) and x lines (cols)
    y, x = np.ogrid[:height, :width]
    
    # Generate checkerboard pattern based on (x+y) parity
    # This creates a boolean mask: True for white, False for black
    # We divide by pixel_size to control the check size (keep it 1 for your test)
    grid = ((x // pixel_size) + (y // pixel_size)) % 2 == 0
    
    # Convert boolean (True/False) to grayscale (255/0)
    # uint8 is standard for image data
    image_data = (grid.astype(np.uint8) * 255)
    
    return Image.fromarray(image_data, mode='L')

if __name__ == "__main__":
    print(f"Generating {WIDTH}x{HEIGHT} 1-pixel checkerboard...")
    
    # 1. Generate the 1:1 pixel perfect map
    img = create_checkerboard(WIDTH, HEIGHT, pixel_size=1)
    img.save("test_pattern_1px.png")
    print("Saved: test_pattern_1px.png")
    
    # 2. Generate a 4-pixel version (easier to see with naked eye initially)
    # If the 1px looks like gray soup, try this one to verify connection.
    img_large = create_checkerboard(WIDTH, HEIGHT, pixel_size=4)
    img_large.save("test_pattern_4px.png")
    print("Saved: test_pattern_4px.png")
