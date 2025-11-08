# Image Metadata Viewer

A visual tool for examining detailed information about image files. Extract metadata such as resolution, file size, EXIF data (camera model, date taken, GPS info), and color mode with an intuitive graphical interface.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

### Core Functionality
- **Metadata Extraction**: Automatically extracts comprehensive metadata from images
  - Resolution and dimensions
  - File size and format
  - Color mode
  - EXIF data (camera settings, date taken, etc.)
  - GPS information (coordinates, altitude, etc.)

- **Visual Interface**: Clean, user-friendly GUI built with tkinter
  - Thumbnail preview
  - Tabbed interface for organized data display
  - Easy navigation between different metadata categories

- **Export Options**: Multiple export formats
  - Text files (.txt) with formatted metadata
  - CSV files for spreadsheet analysis
  - Camera settings comparison exports

### Advanced Features
- **Batch Analysis**: Process multiple images at once
  - Compare metadata across multiple files
  - View results in organized table format
  - Export batch results to CSV

- **Camera Settings Comparison**: Compare camera settings across images
  - Side-by-side comparison of ISO, exposure, aperture
  - Identify shooting patterns and preferences
  - Export comparison data for further analysis

- **Offline Operation**: Works completely offline
  - No internet connection required
  - All processing done locally
  - Privacy-focused design

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/image-metadata-viewer.git
cd image-metadata-viewer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

Launch the application with:
```bash
python image_viewer.py
```

### Single Image Analysis

1. Click **File → Open Image** or use the "Open Image" button
2. Select an image file (supports JPG, PNG, BMP, GIF, TIFF, WebP)
3. View the metadata in different tabs:
   - **Basic Info**: Resolution, file size, format, aspect ratio
   - **EXIF Data**: All available EXIF metadata
   - **GPS Info**: Location data if available
   - **Camera Settings**: Camera-specific settings

### Batch Analysis

1. Click **File → Batch Analysis** or use the "Batch Analysis" button
2. Select multiple image files
3. View results in the "Batch Analysis" tab
4. Export to CSV for further analysis

### Camera Settings Comparison

1. Perform batch analysis on multiple images
2. Navigate to the "Batch Analysis" tab
3. Click "Compare Camera Settings"
4. View side-by-side comparison of camera settings
5. Export comparison to CSV if needed

### Exporting Data

#### Export Single Image to Text
1. Load an image
2. Click **Export → Export to Text**
3. Find the exported file in the `exports` folder

#### Export Batch to CSV
1. Perform batch analysis
2. Click **Export → Export to CSV**
3. Open the CSV file in Excel or any spreadsheet application

#### Export Camera Comparison
1. Perform batch analysis
2. Click **Export → Export Camera Comparison**
3. Find the comparison CSV in the `exports` folder

## Supported File Formats

- JPEG/JPG
- PNG
- BMP
- GIF
- TIFF
- WebP

## Project Structure

```
image-metadata-viewer/
├── metadata_extractor.py   # Core metadata extraction module
├── export_handler.py        # Export functionality (text, CSV)
├── image_viewer.py          # Main GUI application
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore             # Git ignore rules
└── exports/               # Default export directory (auto-created)
```

## Module Documentation

### metadata_extractor.py

The `ImageMetadataExtractor` class provides core functionality for extracting metadata:

```python
from metadata_extractor import ImageMetadataExtractor

# Create extractor
extractor = ImageMetadataExtractor("path/to/image.jpg")

# Extract all metadata
metadata = extractor.extract_all_metadata()

# Get specific metadata
basic_info = extractor.extract_basic_metadata()
exif_data = extractor.extract_exif_data()
camera_settings = extractor.get_camera_settings()

# Generate thumbnail
thumbnail = extractor.get_thumbnail(size=(200, 200))
```

### export_handler.py

The `MetadataExporter` class handles exporting metadata:

```python
from export_handler import MetadataExporter

# Create exporter
exporter = MetadataExporter(output_dir="exports")

# Export single image to text
exporter.export_to_text(metadata)

# Export batch to CSV
exporter.export_to_csv(metadata_list)

# Export camera comparison
exporter.export_camera_comparison(camera_settings_list)
```

## Technical Details

### Metadata Extraction

The tool uses the **Pillow (PIL)** library to:
- Open and read image files
- Extract EXIF data using PIL's internal EXIF parser
- Decode GPS coordinates from EXIF tags
- Generate thumbnails efficiently

### GPS Coordinate Conversion

GPS coordinates are automatically converted from DMS (Degrees, Minutes, Seconds) format to decimal format for easier use in mapping applications.

### EXIF Tags Decoded

Common EXIF tags include:
- Camera make and model
- Date/time original
- ISO speed
- Exposure time (shutter speed)
- F-number (aperture)
- Focal length
- Flash settings
- White balance
- Metering mode
- And many more...

## Use Cases

### Photography Workflow
- Review camera settings used for successful shots
- Compare settings across multiple images
- Extract GPS data from geotagged photos
- Archive metadata before editing

### Forensic Analysis
- Verify image authenticity
- Extract hidden metadata
- Analyze image properties
- Document evidence

### Digital Asset Management
- Catalog image libraries
- Extract metadata for database import
- Batch process entire photo collections
- Generate reports for assets

### Education
- Learn about image file formats
- Understand camera settings
- Study metadata standards
- Practice Python programming

## Troubleshooting

### No EXIF Data Found
Some images may not have EXIF data:
- Screenshots typically have no EXIF data
- Edited images may have stripped EXIF data
- Some formats (GIF, BMP) don't support EXIF

### GPS Data Not Available
GPS data requires:
- Camera with GPS capability
- GPS enabled when photo was taken
- EXIF data not removed during editing

### Image Won't Load
Ensure:
- File format is supported
- File is not corrupted
- You have read permissions for the file

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Future Enhancements

Potential features for future releases:
- Support for RAW image formats
- Histogram display
- Color profile analysis
- Metadata editing capabilities
- Map view for GPS coordinates
- Database integration
- Web-based interface option
- Plugin system for custom metadata extractors

## Acknowledgments

- Built with [Pillow](https://python-pillow.org/) - The friendly PIL fork
- GUI built with tkinter - Python's standard GUI library
- Inspired by the need for offline, privacy-focused metadata tools

## Contact

For questions, issues, or suggestions, please open an issue on GitHub.

## Keywords

Python, Pillow, PIL, Image Processing, Metadata Extraction, EXIF Data, GPS Data, Photo Management, Digital Forensics, Camera Settings, Batch Processing, Image Analysis, GUI Application, Tkinter
