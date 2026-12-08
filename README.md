# JPEG to PNG Converter

A Python script built with [Pillow](https://python-pillow.org/) that converts single `.jpg`/`.jpeg` files or entire folders of JPEG images into `.png` format. It supports automatic output/subfolder creation, optional proportional resizing, basic visual effects, and EXIF orientation correction.

## Features

- **Single File or Bulk Folder Conversion:** Point it at one JPEG image or an entire directory of JPEGs.
- **Flexible Output & Subfolders:** Saves to a specified output directory, creating folders automatically if they do not exist, with an optional subfolder name.
- **Optional Resizing:** Scale images by target pixel width or percentage while keeping their aspect ratio.
- **Basic Visual Effects:** Apply `grayscale`, `blur`, `sharpen`, `contour`, or `invert`—or skip effects and convert directly.
- **Orientation Fix:** Applies EXIF transpose so camera and phone photos keep their proper orientation.

## Requirements

- Python 3.9+
- Pillow

Install Pillow before running the script:

```bash
pip install Pillow
```

Usage
Run the converter script from your terminal or IDE:

Bash
python JPEGtoPNGConverter.py
Follow the interactive prompts:

Input path: Enter the path to a single .jpg/.jpeg file or a folder containing JPEG files.

Main output folder: Enter where the .png files should be saved (created automatically if missing).

Subfolder (optional): Enter a subfolder name to create inside the main output folder, or press Enter to save directly in the main folder.

Resize (optional): Choose whether to resize by target width (in pixels) or scale percentage.

Effect (optional): Choose an effect (none, grayscale, blur, sharpen, contour, or invert) and wait for conversion to finish.