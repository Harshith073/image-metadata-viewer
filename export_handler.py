"""
Module for exporting image metadata to various formats (text, CSV).
"""

import csv
import os
from typing import Dict, List, Any
from datetime import datetime


class MetadataExporter:
    """Handle exporting metadata to different formats."""

    def __init__(self, output_dir: str = "exports"):
        """
        Initialize the exporter.

        Args:
            output_dir: Directory to save exported files
        """
        self.output_dir = output_dir
        self._ensure_output_dir()

    def _ensure_output_dir(self):
        """Create output directory if it doesn't exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def export_to_text(self, metadata: Dict[str, Any], filename: str = None) -> str:
        """
        Export metadata to a text file.

        Args:
            metadata: Dictionary containing metadata
            filename: Output filename (auto-generated if None)

        Returns:
            Path to the exported file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"metadata_{timestamp}.txt"

        filepath = os.path.join(self.output_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("IMAGE METADATA REPORT\n")
            f.write("=" * 80 + "\n\n")

            # Basic Information
            if 'basic' in metadata:
                f.write("BASIC INFORMATION\n")
                f.write("-" * 80 + "\n")
                for key, value in metadata['basic'].items():
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
                f.write("\n")

            # EXIF Data
            if 'exif' in metadata and metadata['exif']:
                f.write("EXIF DATA\n")
                f.write("-" * 80 + "\n")
                for key, value in metadata['exif'].items():
                    if key != 'gps':  # Handle GPS separately
                        f.write(f"{key}: {value}\n")
                f.write("\n")

                # GPS Information
                if 'gps' in metadata['exif']:
                    f.write("GPS INFORMATION\n")
                    f.write("-" * 80 + "\n")
                    for key, value in metadata['exif']['gps'].items():
                        f.write(f"{key}: {value}\n")
                    f.write("\n")

            f.write("=" * 80 + "\n")
            f.write(f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

        return filepath

    def export_to_csv(self, metadata_list: List[Dict[str, Any]], filename: str = None) -> str:
        """
        Export multiple images' metadata to a CSV file.

        Args:
            metadata_list: List of metadata dictionaries
            filename: Output filename (auto-generated if None)

        Returns:
            Path to the exported file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"metadata_batch_{timestamp}.csv"

        filepath = os.path.join(self.output_dir, filename)

        if not metadata_list:
            return filepath

        # Collect all possible fields
        fieldnames = set()
        for metadata in metadata_list:
            if 'basic' in metadata:
                for key in metadata['basic'].keys():
                    fieldnames.add(f"basic_{key}")

            if 'exif' in metadata:
                for key in metadata['exif'].keys():
                    if key != 'gps':
                        fieldnames.add(f"exif_{key}")

            if 'exif' in metadata and 'gps' in metadata['exif']:
                for key in metadata['exif']['gps'].keys():
                    fieldnames.add(f"gps_{key}")

        fieldnames = sorted(list(fieldnames))

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for metadata in metadata_list:
                row = {}

                # Add basic metadata
                if 'basic' in metadata:
                    for key, value in metadata['basic'].items():
                        row[f"basic_{key}"] = value

                # Add EXIF metadata
                if 'exif' in metadata:
                    for key, value in metadata['exif'].items():
                        if key != 'gps':
                            row[f"exif_{key}"] = self._format_value(value)

                # Add GPS metadata
                if 'exif' in metadata and 'gps' in metadata['exif']:
                    for key, value in metadata['exif']['gps'].items():
                        row[f"gps_{key}"] = self._format_value(value)

                writer.writerow(row)

        return filepath

    def export_camera_comparison(self, camera_settings_list: List[Dict[str, Any]],
                                 filename: str = None) -> str:
        """
        Export camera settings comparison to CSV.

        Args:
            camera_settings_list: List of camera settings dictionaries
            filename: Output filename (auto-generated if None)

        Returns:
            Path to the exported file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"camera_comparison_{timestamp}.csv"

        filepath = os.path.join(self.output_dir, filename)

        if not camera_settings_list:
            return filepath

        # Get all unique fields
        fieldnames = set()
        for settings in camera_settings_list:
            fieldnames.update(settings.keys())

        fieldnames = sorted(list(fieldnames))

        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

            for settings in camera_settings_list:
                row = {key: self._format_value(settings.get(key, 'N/A'))
                       for key in fieldnames}
                writer.writerow(row)

        return filepath

    def _format_value(self, value: Any) -> str:
        """
        Format a value for export.

        Args:
            value: Value to format

        Returns:
            Formatted string
        """
        if isinstance(value, (list, tuple)):
            return ', '.join(str(v) for v in value)
        elif isinstance(value, dict):
            return str(value)
        else:
            return str(value)
