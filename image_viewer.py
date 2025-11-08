"""
Main GUI application for Image Metadata Viewer.
Built with tkinter for a clean, user-friendly interface.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
from typing import List, Dict, Any
from metadata_extractor import ImageMetadataExtractor
from export_handler import MetadataExporter


class ImageMetadataViewer:
    """Main application class for the Image Metadata Viewer."""

    def __init__(self, root):
        """
        Initialize the application.

        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Image Metadata Viewer")
        self.root.geometry("1200x800")

        # Data storage
        self.current_extractor = None
        self.current_metadata = None
        self.batch_images = []
        self.batch_metadata = []
        self.exporter = MetadataExporter()

        # Setup UI
        self.setup_menu()
        self.setup_ui()

    def setup_menu(self):
        """Create the menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Image", command=self.open_image)
        file_menu.add_command(label="Batch Analysis", command=self.batch_analysis)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        # Export menu
        export_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Export", menu=export_menu)
        export_menu.add_command(label="Export to Text", command=self.export_text)
        export_menu.add_command(label="Export to CSV", command=self.export_csv)
        export_menu.add_command(label="Export Camera Comparison", command=self.export_camera_comparison)

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)

    def setup_ui(self):
        """Setup the main user interface."""
        # Create main container
        main_container = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Left panel - Image preview
        left_frame = ttk.Frame(main_container)
        main_container.add(left_frame, weight=1)

        # Image preview label
        preview_label = ttk.Label(left_frame, text="Image Preview", font=('Arial', 12, 'bold'))
        preview_label.pack(pady=5)

        # Canvas for image
        self.image_canvas = tk.Canvas(left_frame, bg='gray', width=400, height=400)
        self.image_canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Buttons frame
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Button(button_frame, text="Open Image", command=self.open_image).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Batch Analysis", command=self.batch_analysis).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Clear", command=self.clear_display).pack(side=tk.LEFT, padx=2)

        # Right panel - Metadata display
        right_frame = ttk.Frame(main_container)
        main_container.add(right_frame, weight=1)

        # Notebook for different views
        self.notebook = ttk.Notebook(right_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        # Basic info tab
        self.basic_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.basic_frame, text="Basic Info")
        self.setup_basic_tab()

        # EXIF data tab
        self.exif_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.exif_frame, text="EXIF Data")
        self.setup_exif_tab()

        # GPS data tab
        self.gps_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.gps_frame, text="GPS Info")
        self.setup_gps_tab()

        # Camera settings tab
        self.camera_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.camera_frame, text="Camera Settings")
        self.setup_camera_tab()

        # Batch analysis tab
        self.batch_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.batch_frame, text="Batch Analysis")
        self.setup_batch_tab()

    def setup_basic_tab(self):
        """Setup the basic information tab."""
        self.basic_text = scrolledtext.ScrolledText(self.basic_frame, wrap=tk.WORD,
                                                     width=50, height=30, font=('Courier', 10))
        self.basic_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def setup_exif_tab(self):
        """Setup the EXIF data tab."""
        self.exif_text = scrolledtext.ScrolledText(self.exif_frame, wrap=tk.WORD,
                                                    width=50, height=30, font=('Courier', 10))
        self.exif_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def setup_gps_tab(self):
        """Setup the GPS information tab."""
        self.gps_text = scrolledtext.ScrolledText(self.gps_frame, wrap=tk.WORD,
                                                   width=50, height=30, font=('Courier', 10))
        self.gps_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def setup_camera_tab(self):
        """Setup the camera settings tab."""
        self.camera_text = scrolledtext.ScrolledText(self.camera_frame, wrap=tk.WORD,
                                                      width=50, height=30, font=('Courier', 10))
        self.camera_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

    def setup_batch_tab(self):
        """Setup the batch analysis tab."""
        # Treeview for batch results
        columns = ('Filename', 'Resolution', 'Size', 'Format', 'Camera')
        self.batch_tree = ttk.Treeview(self.batch_frame, columns=columns, show='headings')

        for col in columns:
            self.batch_tree.heading(col, text=col)
            self.batch_tree.column(col, width=120)

        self.batch_tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(self.batch_frame, orient=tk.VERTICAL, command=self.batch_tree.yview)
        self.batch_tree.configure(yscrollcommand=scrollbar.set)

        # Buttons for batch operations
        batch_buttons = ttk.Frame(self.batch_frame)
        batch_buttons.pack(fill=tk.X, padx=5, pady=5)

        ttk.Button(batch_buttons, text="Compare Camera Settings",
                   command=self.show_camera_comparison).pack(side=tk.LEFT, padx=2)
        ttk.Button(batch_buttons, text="Export Batch to CSV",
                   command=self.export_csv).pack(side=tk.LEFT, padx=2)

    def open_image(self):
        """Open and analyze a single image."""
        filetypes = (
            ('Image files', '*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp'),
            ('All files', '*.*')
        )

        filename = filedialog.askopenfilename(
            title='Open an image',
            filetypes=filetypes
        )

        if filename:
            self.load_and_display_image(filename)

    def load_and_display_image(self, filepath: str):
        """
        Load and display an image with its metadata.

        Args:
            filepath: Path to the image file
        """
        try:
            # Close previous extractor if exists
            if self.current_extractor:
                self.current_extractor.close()

            # Create new extractor
            self.current_extractor = ImageMetadataExtractor(filepath)

            # Extract metadata
            self.current_metadata = self.current_extractor.extract_all_metadata()

            # Display thumbnail
            self.display_thumbnail()

            # Display metadata
            self.display_basic_info()
            self.display_exif_data()
            self.display_gps_info()
            self.display_camera_settings()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {str(e)}")

    def display_thumbnail(self):
        """Display the image thumbnail on canvas."""
        if not self.current_extractor:
            return

        thumbnail = self.current_extractor.get_thumbnail(size=(380, 380))
        if thumbnail:
            # Convert to PhotoImage
            self.photo = ImageTk.PhotoImage(thumbnail)

            # Clear canvas
            self.image_canvas.delete("all")

            # Calculate center position
            canvas_width = self.image_canvas.winfo_width()
            canvas_height = self.image_canvas.winfo_height()

            if canvas_width <= 1:  # Not yet rendered
                canvas_width = 400
                canvas_height = 400

            x = canvas_width // 2
            y = canvas_height // 2

            # Display image
            self.image_canvas.create_image(x, y, image=self.photo, anchor=tk.CENTER)

    def display_basic_info(self):
        """Display basic information in the text widget."""
        self.basic_text.delete(1.0, tk.END)

        if not self.current_metadata or 'basic' not in self.current_metadata:
            self.basic_text.insert(tk.END, "No basic information available.\n")
            return

        basic = self.current_metadata['basic']

        self.basic_text.insert(tk.END, "BASIC INFORMATION\n")
        self.basic_text.insert(tk.END, "=" * 50 + "\n\n")

        for key, value in basic.items():
            label = key.replace('_', ' ').title()
            self.basic_text.insert(tk.END, f"{label:.<30} {value}\n")

    def display_exif_data(self):
        """Display EXIF data in the text widget."""
        self.exif_text.delete(1.0, tk.END)

        if not self.current_metadata or 'exif' not in self.current_metadata:
            self.exif_text.insert(tk.END, "No EXIF data available.\n")
            return

        exif = self.current_metadata['exif']

        if not exif:
            self.exif_text.insert(tk.END, "No EXIF data found in this image.\n")
            return

        self.exif_text.insert(tk.END, "EXIF DATA\n")
        self.exif_text.insert(tk.END, "=" * 50 + "\n\n")

        for key, value in exif.items():
            if key != 'gps':  # GPS handled separately
                self.exif_text.insert(tk.END, f"{key}:\n  {value}\n\n")

    def display_gps_info(self):
        """Display GPS information in the text widget."""
        self.gps_text.delete(1.0, tk.END)

        if not self.current_metadata or 'exif' not in self.current_metadata:
            self.gps_text.insert(tk.END, "No GPS data available.\n")
            return

        exif = self.current_metadata['exif']

        if 'gps' not in exif or not exif['gps']:
            self.gps_text.insert(tk.END, "No GPS data found in this image.\n")
            return

        gps = exif['gps']

        self.gps_text.insert(tk.END, "GPS INFORMATION\n")
        self.gps_text.insert(tk.END, "=" * 50 + "\n\n")

        # Highlight coordinates if available
        if 'coordinates' in gps:
            self.gps_text.insert(tk.END, f"Coordinates: {gps['coordinates']}\n")
            self.gps_text.insert(tk.END, f"Latitude: {gps.get('latitude_decimal', 'N/A')}\n")
            self.gps_text.insert(tk.END, f"Longitude: {gps.get('longitude_decimal', 'N/A')}\n\n")

        self.gps_text.insert(tk.END, "Detailed GPS Data:\n")
        self.gps_text.insert(tk.END, "-" * 50 + "\n")

        for key, value in gps.items():
            if key not in ['coordinates', 'latitude_decimal', 'longitude_decimal']:
                self.gps_text.insert(tk.END, f"{key}:\n  {value}\n\n")

    def display_camera_settings(self):
        """Display camera settings in the text widget."""
        self.camera_text.delete(1.0, tk.END)

        if not self.current_extractor:
            self.camera_text.insert(tk.END, "No camera settings available.\n")
            return

        settings = self.current_extractor.get_camera_settings()

        self.camera_text.insert(tk.END, "CAMERA SETTINGS\n")
        self.camera_text.insert(tk.END, "=" * 50 + "\n\n")

        for key, value in settings.items():
            label = key.replace('_', ' ').title()
            self.camera_text.insert(tk.END, f"{label:.<30} {value}\n")

    def batch_analysis(self):
        """Perform batch analysis on multiple images."""
        filetypes = (
            ('Image files', '*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp'),
            ('All files', '*.*')
        )

        filenames = filedialog.askopenfilenames(
            title='Select images for batch analysis',
            filetypes=filetypes
        )

        if not filenames:
            return

        # Clear previous batch data
        self.batch_images = []
        self.batch_metadata = []

        # Clear treeview
        for item in self.batch_tree.get_children():
            self.batch_tree.delete(item)

        # Process each image
        for filepath in filenames:
            try:
                extractor = ImageMetadataExtractor(filepath)
                metadata = extractor.extract_all_metadata()

                self.batch_images.append(filepath)
                self.batch_metadata.append(metadata)

                # Add to treeview
                basic = metadata.get('basic', {})
                exif = metadata.get('exif', {})

                camera = exif.get('Model', 'N/A')
                if camera == 'N/A':
                    camera = exif.get('Make', 'N/A')

                self.batch_tree.insert('', tk.END, values=(
                    basic.get('filename', 'Unknown'),
                    basic.get('resolution', 'N/A'),
                    basic.get('file_size', 'N/A'),
                    basic.get('format', 'N/A'),
                    camera
                ))

                extractor.close()

            except Exception as e:
                print(f"Error processing {filepath}: {e}")

        # Switch to batch tab
        self.notebook.select(self.batch_frame)

        messagebox.showinfo("Batch Analysis",
                            f"Analyzed {len(self.batch_metadata)} images successfully.")

    def show_camera_comparison(self):
        """Show camera settings comparison for batch images."""
        if not self.batch_metadata:
            messagebox.showwarning("No Data", "Please run batch analysis first.")
            return

        # Create comparison window
        comparison_window = tk.Toplevel(self.root)
        comparison_window.title("Camera Settings Comparison")
        comparison_window.geometry("900x600")

        # Create treeview for comparison
        columns = ('Image', 'Camera', 'ISO', 'Exposure', 'F-Number', 'Focal Length', 'Date')
        tree = ttk.Treeview(comparison_window, columns=columns, show='headings')

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)

        tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Populate with data
        for i, metadata in enumerate(self.batch_metadata):
            extractor = ImageMetadataExtractor(self.batch_images[i])
            extractor.metadata = metadata
            settings = extractor.get_camera_settings()

            tree.insert('', tk.END, values=(
                os.path.basename(self.batch_images[i]),
                settings.get('camera_model', 'N/A'),
                settings.get('iso', 'N/A'),
                settings.get('exposure_time', 'N/A'),
                settings.get('f_number', 'N/A'),
                settings.get('focal_length', 'N/A'),
                settings.get('date_taken', 'N/A')
            ))

    def export_text(self):
        """Export current metadata to text file."""
        if not self.current_metadata:
            messagebox.showwarning("No Data", "Please load an image first.")
            return

        try:
            filepath = self.exporter.export_to_text(self.current_metadata)
            messagebox.showinfo("Export Successful",
                                f"Metadata exported to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export: {str(e)}")

    def export_csv(self):
        """Export batch metadata to CSV file."""
        if not self.batch_metadata:
            messagebox.showwarning("No Data", "Please run batch analysis first.")
            return

        try:
            filepath = self.exporter.export_to_csv(self.batch_metadata)
            messagebox.showinfo("Export Successful",
                                f"Batch metadata exported to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export: {str(e)}")

    def export_camera_comparison(self):
        """Export camera settings comparison to CSV."""
        if not self.batch_metadata:
            messagebox.showwarning("No Data", "Please run batch analysis first.")
            return

        try:
            # Extract camera settings for all images
            camera_settings_list = []
            for i, metadata in enumerate(self.batch_metadata):
                extractor = ImageMetadataExtractor(self.batch_images[i])
                extractor.metadata = metadata
                settings = extractor.get_camera_settings()
                settings['filename'] = os.path.basename(self.batch_images[i])
                camera_settings_list.append(settings)

            filepath = self.exporter.export_camera_comparison(camera_settings_list)
            messagebox.showinfo("Export Successful",
                                f"Camera comparison exported to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export: {str(e)}")

    def clear_display(self):
        """Clear all displays."""
        if self.current_extractor:
            self.current_extractor.close()

        self.current_extractor = None
        self.current_metadata = None

        self.image_canvas.delete("all")
        self.basic_text.delete(1.0, tk.END)
        self.exif_text.delete(1.0, tk.END)
        self.gps_text.delete(1.0, tk.END)
        self.camera_text.delete(1.0, tk.END)

    def show_about(self):
        """Show about dialog."""
        about_text = """
Image Metadata Viewer v1.0

A visual tool for examining detailed information about image files.

Features:
• Extract resolution, file size, EXIF data
• Display camera model, date taken, GPS info
• Show thumbnails and metadata in clean interface
• Export to text or CSV formats
• Batch analysis of multiple images
• Compare camera settings

Built with Python and Pillow library.
        """
        messagebox.showinfo("About", about_text)


def main():
    """Main entry point for the application."""
    root = tk.Tk()
    app = ImageMetadataViewer(root)
    root.mainloop()


if __name__ == "__main__":
    main()
