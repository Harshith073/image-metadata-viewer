"""
Core module for extracting metadata from image files.
Handles EXIF data, basic properties, and GPS information.
"""

from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import os
from datetime import datetime
from typing import Dict, Any, Optional, Tuple


class ImageMetadataExtractor:
    """Extract and process metadata from image files."""

    def __init__(self, image_path: str):
        """
        Initialize the extractor with an image path.

        Args:
            image_path: Path to the image file
        """
        self.image_path = image_path
        self.image = None
        self.metadata = {}

    def load_image(self) -> bool:
        """
        Load the image file.

        Returns:
            True if successful, False otherwise
        """
        try:
            self.image = Image.open(self.image_path)
            return True
        except Exception as e:
            print(f"Error loading image: {e}")
            return False

    def extract_basic_metadata(self) -> Dict[str, Any]:
        """
        Extract basic metadata from the image.

        Returns:
            Dictionary containing basic metadata
        """
        if not self.image:
            return {}

        basic_info = {
            'filename': os.path.basename(self.image_path),
            'filepath': self.image_path,
            'file_size': self._get_file_size(),
            'format': self.image.format,
            'mode': self.image.mode,
            'width': self.image.width,
            'height': self.image.height,
            'resolution': f"{self.image.width} x {self.image.height}",
            'aspect_ratio': self._calculate_aspect_ratio(),
        }

        return basic_info

    def extract_exif_data(self) -> Dict[str, Any]:
        """
        Extract EXIF data from the image.

        Returns:
            Dictionary containing EXIF metadata
        """
        if not self.image:
            return {}

        exif_data = {}

        try:
            exif = self.image._getexif()
            if exif:
                for tag_id, value in exif.items():
                    tag = TAGS.get(tag_id, tag_id)

                    # Handle GPS data separately
                    if tag == "GPSInfo":
                        exif_data['gps'] = self._decode_gps_info(value)
                    else:
                        # Convert bytes to string if needed
                        if isinstance(value, bytes):
                            try:
                                value = value.decode('utf-8', errors='ignore')
                            except:
                                value = str(value)
                        exif_data[tag] = value
        except AttributeError:
            # No EXIF data available
            pass
        except Exception as e:
            print(f"Error extracting EXIF data: {e}")

        return exif_data

    def _decode_gps_info(self, gps_info: Dict) -> Dict[str, Any]:
        """
        Decode GPS information from EXIF data.

        Args:
            gps_info: Raw GPS data from EXIF

        Returns:
            Dictionary containing decoded GPS information
        """
        gps_data = {}

        for key in gps_info.keys():
            tag = GPSTAGS.get(key, key)
            gps_data[tag] = gps_info[key]

        # Calculate decimal coordinates if available
        if 'GPSLatitude' in gps_data and 'GPSLongitude' in gps_data:
            lat = self._convert_to_degrees(gps_data['GPSLatitude'])
            lon = self._convert_to_degrees(gps_data['GPSLongitude'])

            # Apply hemisphere
            if gps_data.get('GPSLatitudeRef') == 'S':
                lat = -lat
            if gps_data.get('GPSLongitudeRef') == 'W':
                lon = -lon

            gps_data['latitude_decimal'] = lat
            gps_data['longitude_decimal'] = lon
            gps_data['coordinates'] = f"{lat}, {lon}"

        return gps_data

    def _convert_to_degrees(self, value: Tuple) -> float:
        """
        Convert GPS coordinates to decimal degrees.

        Args:
            value: Tuple of (degrees, minutes, seconds)

        Returns:
            Decimal degree value
        """
        d, m, s = value
        return float(d) + float(m) / 60.0 + float(s) / 3600.0

    def _get_file_size(self) -> str:
        """
        Get human-readable file size.

        Returns:
            Formatted file size string
        """
        size_bytes = os.path.getsize(self.image_path)

        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0

        return f"{size_bytes:.2f} TB"

    def _calculate_aspect_ratio(self) -> str:
        """
        Calculate the aspect ratio of the image.

        Returns:
            Formatted aspect ratio string
        """
        from math import gcd

        width = self.image.width
        height = self.image.height
        divisor = gcd(width, height)

        return f"{width // divisor}:{height // divisor}"

    def extract_all_metadata(self) -> Dict[str, Any]:
        """
        Extract all available metadata from the image.

        Returns:
            Dictionary containing all metadata
        """
        if not self.load_image():
            return {}

        self.metadata = {
            'basic': self.extract_basic_metadata(),
            'exif': self.extract_exif_data(),
        }

        return self.metadata

    def get_thumbnail(self, size: Tuple[int, int] = (200, 200)) -> Optional[Image.Image]:
        """
        Generate a thumbnail of the image.

        Args:
            size: Tuple of (width, height) for thumbnail

        Returns:
            PIL Image object or None
        """
        if not self.image:
            if not self.load_image():
                return None

        try:
            # Create a copy to avoid modifying original
            thumbnail = self.image.copy()
            thumbnail.thumbnail(size, Image.Resampling.LANCZOS)
            return thumbnail
        except Exception as e:
            print(f"Error creating thumbnail: {e}")
            return None

    def get_camera_settings(self) -> Dict[str, Any]:
        """
        Extract camera-specific settings from EXIF data.

        Returns:
            Dictionary containing camera settings
        """
        if not self.metadata.get('exif'):
            self.extract_exif_data()

        exif = self.metadata.get('exif', {})

        camera_settings = {
            'camera_make': exif.get('Make', 'N/A'),
            'camera_model': exif.get('Model', 'N/A'),
            'lens_model': exif.get('LensModel', 'N/A'),
            'date_taken': exif.get('DateTime', exif.get('DateTimeOriginal', 'N/A')),
            'iso': exif.get('ISOSpeedRatings', 'N/A'),
            'exposure_time': exif.get('ExposureTime', 'N/A'),
            'f_number': exif.get('FNumber', 'N/A'),
            'focal_length': exif.get('FocalLength', 'N/A'),
            'flash': exif.get('Flash', 'N/A'),
            'white_balance': exif.get('WhiteBalance', 'N/A'),
            'exposure_program': exif.get('ExposureProgram', 'N/A'),
            'metering_mode': exif.get('MeteringMode', 'N/A'),
        }

        return camera_settings

    def close(self):
        """Close the image file."""
        if self.image:
            self.image.close()
