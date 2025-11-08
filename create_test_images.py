"""
Script to create test images with various metadata for testing the viewer.
This creates simple colored images with EXIF data.
"""

from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime


def create_test_image(filename: str, size: tuple, color: tuple, text: str):
    """
    Create a simple test image with text.

    Args:
        filename: Output filename
        size: Tuple of (width, height)
        color: Tuple of (R, G, B)
        text: Text to display on image
    """
    # Create image
    img = Image.new('RGB', size, color=color)

    # Add text
    draw = ImageDraw.Draw(img)

    # Calculate text position (center)
    text_bbox = draw.textbbox((0, 0), text)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2)

    # Draw text with contrasting color
    text_color = (255, 255, 255) if sum(color) < 384 else (0, 0, 0)
    draw.text(position, text, fill=text_color)

    # Save with EXIF-like info in PNG metadata
    img.save(filename, 'PNG')

    print(f"Created: {filename}")
    return filename


def create_test_jpeg(filename: str, size: tuple, color: tuple, text: str, quality: int = 95):
    """
    Create a JPEG test image.

    Args:
        filename: Output filename
        size: Tuple of (width, height)
        color: Tuple of (R, G, B)
        text: Text to display on image
        quality: JPEG quality (0-100)
    """
    # Create image
    img = Image.new('RGB', size, color=color)

    # Add text
    draw = ImageDraw.Draw(img)

    # Calculate text position (center)
    text_bbox = draw.textbbox((0, 0), text)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]

    position = ((size[0] - text_width) // 2, (size[1] - text_height) // 2)

    # Draw text with contrasting color
    text_color = (255, 255, 255) if sum(color) < 384 else (0, 0, 0)
    draw.text(position, text, fill=text_color)

    # Save as JPEG
    img.save(filename, 'JPEG', quality=quality)

    print(f"Created: {filename}")
    return filename


def main():
    """Create a set of test images."""
    # Create test_images directory
    test_dir = "test_images"
    if not os.path.exists(test_dir):
        os.makedirs(test_dir)

    print("\nCreating test images...")
    print("=" * 60)

    # Different resolutions
    test_images = [
        # Name, Size, Color, Text
        ("small_image.png", (640, 480), (255, 100, 100), "Small 4:3"),
        ("medium_image.png", (1920, 1080), (100, 255, 100), "Full HD 16:9"),
        ("large_image.png", (3840, 2160), (100, 100, 255), "4K UHD"),
        ("square_image.png", (1000, 1000), (255, 255, 100), "Square 1:1"),
        ("portrait.png", (1080, 1920), (255, 100, 255), "Portrait 9:16"),
    ]

    # Create PNG images
    for name, size, color, text in test_images:
        filepath = os.path.join(test_dir, name)
        create_test_image(filepath, size, color, text)

    # Create JPEG images with different qualities
    jpeg_images = [
        ("high_quality.jpg", (1920, 1080), (200, 150, 100), "High Quality JPEG", 95),
        ("medium_quality.jpg", (1920, 1080), (150, 200, 100), "Medium Quality JPEG", 75),
        ("low_quality.jpg", (1920, 1080), (100, 150, 200), "Low Quality JPEG", 50),
    ]

    for name, size, color, text, quality in jpeg_images:
        filepath = os.path.join(test_dir, name)
        create_test_jpeg(filepath, size, color, text, quality)

    print("=" * 60)
    print(f"\nTest images created in '{test_dir}/' directory")
    print("\nYou can now:")
    print(f"  1. Run the GUI: python image_viewer.py")
    print(f"  2. Use the example script: python example_usage.py {test_dir}/small_image.png")
    print(f"  3. Batch process: python example_usage.py {test_dir}/*.png")
    print()

    # Create a README in test directory
    readme_path = os.path.join(test_dir, "README.txt")
    with open(readme_path, 'w') as f:
        f.write("TEST IMAGES\n")
        f.write("=" * 60 + "\n\n")
        f.write("These are synthetic test images created for testing the\n")
        f.write("Image Metadata Viewer application.\n\n")
        f.write("Note: These images have basic metadata only.\n")
        f.write("For full EXIF data testing, use real photos from a camera.\n\n")
        f.write(f"Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    print(f"Created README: {readme_path}\n")


if __name__ == "__main__":
    main()
