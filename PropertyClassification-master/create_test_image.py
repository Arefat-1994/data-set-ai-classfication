#!/usr/bin/env python
"""
Create a synthetic test home image for the Property Classification System
"""

import numpy as np
from PIL import Image, ImageDraw
import os

def create_synthetic_home_image(filename='test_home.png', size=(400, 400)):
    """
    Create a synthetic home image with:
    - Blue sky background
    - Green grass
    - Brown house structure
    - Red roof
    - Windows and door
    """
    
    # Create image with RGB mode
    img = Image.new('RGB', size, color=(135, 206, 235))  # Sky blue
    draw = ImageDraw.Draw(img)
    
    # Draw grass (bottom half)
    grass_height = size[1] // 2
    draw.rectangle(
        [(0, grass_height), (size[0], size[1])],
        fill=(34, 139, 34)  # Forest green
    )
    
    # Draw house structure (brown rectangle)
    house_left = size[0] // 4
    house_top = grass_height - 150
    house_right = 3 * size[0] // 4
    house_bottom = grass_height
    
    draw.rectangle(
        [(house_left, house_top), (house_right, house_bottom)],
        fill=(139, 69, 19)  # Brown
    )
    
    # Draw roof (red triangle)
    roof_peak = house_top - 80
    roof_points = [
        (house_left, house_top),
        (house_right, house_top),
        ((house_left + house_right) // 2, roof_peak)
    ]
    draw.polygon(roof_points, fill=(220, 20, 60))  # Crimson red
    
    # Draw door (dark brown rectangle)
    door_left = (house_left + house_right) // 2 - 20
    door_top = house_bottom - 60
    door_right = (house_left + house_right) // 2 + 20
    door_bottom = house_bottom
    
    draw.rectangle(
        [(door_left, door_top), (door_right, door_bottom)],
        fill=(101, 50, 15)  # Dark brown
    )
    
    # Draw door handle (yellow circle)
    handle_x = door_right - 10
    handle_y = (door_top + door_bottom) // 2
    draw.ellipse(
        [(handle_x - 3, handle_y - 3), (handle_x + 3, handle_y + 3)],
        fill=(255, 215, 0)  # Gold
    )
    
    # Draw windows (light blue squares)
    window_size = 25
    window_color = (173, 216, 230)  # Light blue
    
    # Left window
    left_win_x = house_left + 30
    left_win_y = house_top + 40
    draw.rectangle(
        [(left_win_x, left_win_y), (left_win_x + window_size, left_win_y + window_size)],
        fill=window_color
    )
    
    # Right window
    right_win_x = house_right - 30 - window_size
    right_win_y = house_top + 40
    draw.rectangle(
        [(right_win_x, right_win_y), (right_win_x + window_size, right_win_y + window_size)],
        fill=window_color
    )
    
    # Draw window panes (cross lines)
    for win_x, win_y in [(left_win_x, left_win_y), (right_win_x, right_win_y)]:
        mid_x = win_x + window_size // 2
        mid_y = win_y + window_size // 2
        draw.line([(mid_x, win_y), (mid_x, win_y + window_size)], fill=(0, 0, 0), width=1)
        draw.line([(win_x, mid_y), (win_x + window_size, mid_y)], fill=(0, 0, 0), width=1)
    
    # Draw chimney (small brown rectangle on roof)
    chimney_x = (house_left + house_right) // 2 + 40
    chimney_y = house_top - 40
    draw.rectangle(
        [(chimney_x, chimney_y), (chimney_x + 15, chimney_y + 50)],
        fill=(139, 69, 19)  # Brown
    )
    
    # Draw some clouds
    cloud_color = (255, 255, 255)  # White
    
    # Cloud 1
    cloud1_x, cloud1_y = 50, 50
    draw.ellipse([(cloud1_x, cloud1_y), (cloud1_x + 40, cloud1_y + 25)], fill=cloud_color)
    draw.ellipse([(cloud1_x + 20, cloud1_y - 10), (cloud1_x + 60, cloud1_y + 20)], fill=cloud_color)
    draw.ellipse([(cloud1_x + 40, cloud1_y), (cloud1_x + 80, cloud1_y + 25)], fill=cloud_color)
    
    # Cloud 2
    cloud2_x, cloud2_y = 300, 80
    draw.ellipse([(cloud2_x, cloud2_y), (cloud2_x + 35, cloud2_y + 20)], fill=cloud_color)
    draw.ellipse([(cloud2_x + 15, cloud2_y - 8), (cloud2_x + 50, cloud2_y + 18)], fill=cloud_color)
    draw.ellipse([(cloud2_x + 35, cloud2_y), (cloud2_x + 70, cloud2_y + 20)], fill=cloud_color)
    
    # Draw a small tree (green circle on brown trunk)
    tree_x = house_left - 60
    tree_y = grass_height - 80
    
    # Trunk
    draw.rectangle(
        [(tree_x - 5, tree_y), (tree_x + 5, grass_height)],
        fill=(139, 69, 19)  # Brown
    )
    
    # Foliage (green circle)
    draw.ellipse(
        [(tree_x - 30, tree_y - 40), (tree_x + 30, tree_y + 20)],
        fill=(34, 139, 34)  # Forest green
    )
    
    return img


def main():
    """Main function"""
    print("=" * 80)
    print("CREATING SYNTHETIC TEST HOME IMAGE")
    print("=" * 80)
    
    # Create images directory if it doesn't exist
    images_dir = 'images'
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
        print(f"✓ Created {images_dir} directory")
    
    # Create synthetic home image
    print("\nGenerating synthetic home image...")
    img = create_synthetic_home_image()
    
    # Save image
    filepath = os.path.join(images_dir, 'test_home.png')
    img.save(filepath)
    print(f"✓ Saved test image to: {filepath}")
    
    # Display image info
    img_array = np.array(img)
    print(f"\nImage Information:")
    print(f"  Size: {img.size}")
    print(f"  Shape: {img_array.shape}")
    print(f"  Data Type: {img_array.dtype}")
    print(f"  Min Value: {img_array.min()}")
    print(f"  Max Value: {img_array.max()}")
    print(f"  Mean Value: {img_array.mean():.2f}")
    
    print("\n" + "=" * 80)
    print("✓ TEST IMAGE CREATED SUCCESSFULLY")
    print("=" * 80)
    print("\nThe test image has been created with:")
    print("  • Blue sky background")
    print("  • Green grass")
    print("  • Brown house structure")
    print("  • Red roof with chimney")
    print("  • Light blue windows with panes")
    print("  • Brown door with gold handle")
    print("  • White clouds")
    print("  • Green tree with brown trunk")
    print("\nThe image is ready for testing in the GUI application!")
    print("=" * 80)


if __name__ == "__main__":
    main()
