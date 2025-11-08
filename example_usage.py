"""
Example usage of the Image Metadata Viewer modules.
This script demonstrates how to use the metadata extraction and export functionality
without the GUI.
"""

from metadata_extractor import ImageMetadataExtractor
from export_handler import MetadataExporter
import sys


def analyze_single_image(image_path: str):
    """
    Analyze a single image and print its metadata.

    Args:
        image_path: Path to the image file
    """
    print(f"\n{'=' * 80}")
    print(f"Analyzing: {image_path}")
    print(f"{'=' * 80}\n")

    # Create extractor
    extractor = ImageMetadataExtractor(image_path)

    # Extract all metadata
    metadata = extractor.extract_all_metadata()

    # Display basic info
    print("BASIC INFORMATION:")
    print("-" * 80)
    if 'basic' in metadata:
        for key, value in metadata['basic'].items():
            print(f"{key.replace('_', ' ').title():.<40} {value}")
    print()

    # Display camera settings
    print("CAMERA SETTINGS:")
    print("-" * 80)
    camera_settings = extractor.get_camera_settings()
    for key, value in camera_settings.items():
        print(f"{key.replace('_', ' ').title():.<40} {value}")
    print()

    # Display GPS info if available
    if 'exif' in metadata and 'gps' in metadata['exif']:
        print("GPS INFORMATION:")
        print("-" * 80)
        gps = metadata['exif']['gps']
        if 'coordinates' in gps:
            print(f"Coordinates: {gps['coordinates']}")
            print(f"Latitude: {gps.get('latitude_decimal', 'N/A')}")
            print(f"Longitude: {gps.get('longitude_decimal', 'N/A')}")
        print()

    # Close the extractor
    extractor.close()

    return metadata


def batch_analysis_example(image_paths: list):
    """
    Perform batch analysis on multiple images.

    Args:
        image_paths: List of image file paths
    """
    print(f"\n{'=' * 80}")
    print(f"BATCH ANALYSIS - Processing {len(image_paths)} images")
    print(f"{'=' * 80}\n")

    metadata_list = []

    for path in image_paths:
        try:
            extractor = ImageMetadataExtractor(path)
            metadata = extractor.extract_all_metadata()
            metadata_list.append(metadata)

            basic = metadata.get('basic', {})
            print(f"✓ {basic.get('filename', path)}")
            print(f"  Resolution: {basic.get('resolution', 'N/A')}")
            print(f"  Size: {basic.get('file_size', 'N/A')}")
            print()

            extractor.close()
        except Exception as e:
            print(f"✗ Error processing {path}: {e}\n")

    return metadata_list


def export_example(metadata_list: list):
    """
    Demonstrate exporting metadata.

    Args:
        metadata_list: List of metadata dictionaries
    """
    print(f"\n{'=' * 80}")
    print("EXPORTING METADATA")
    print(f"{'=' * 80}\n")

    exporter = MetadataExporter()

    # Export first image to text
    if metadata_list:
        text_file = exporter.export_to_text(metadata_list[0])
        print(f"✓ Exported text report: {text_file}")

    # Export all to CSV
    if len(metadata_list) > 0:
        csv_file = exporter.export_to_csv(metadata_list)
        print(f"✓ Exported CSV report: {csv_file}")

    print()


def main():
    """Main function to demonstrate usage."""
    print("\n" + "=" * 80)
    print("IMAGE METADATA VIEWER - Example Usage")
    print("=" * 80)

    # Check if image paths provided
    if len(sys.argv) < 2:
        print("\nUsage: python example_usage.py <image_path> [image_path2] [image_path3] ...")
        print("\nExample:")
        print("  python example_usage.py photo.jpg")
        print("  python example_usage.py photo1.jpg photo2.jpg photo3.jpg")
        print("\nNote: This is a demonstration script. For full GUI functionality,")
        print("      run: python image_viewer.py")
        return

    image_paths = sys.argv[1:]

    # Single image analysis
    if len(image_paths) == 1:
        metadata = analyze_single_image(image_paths[0])

        # Export example
        exporter = MetadataExporter()
        text_file = exporter.export_to_text(metadata)
        print(f"\n✓ Metadata exported to: {text_file}")

    # Batch analysis
    else:
        metadata_list = batch_analysis_example(image_paths)
        export_example(metadata_list)

    print("\n" + "=" * 80)
    print("Analysis complete!")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
