#!/usr/bin/env python
import os
import argparse
from PIL import Image

def convert_png_to_jpg(directory=".", quality=90):
    """
    Converts all PNG files in a specified directory to JPG format.

    Args:
        directory (str): The path to the directory containing PNG files.
                         Defaults to the current directory.
        quality (int): The quality of the output JPG files (1-100).
                       Defaults to 90.
    """
    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' not found.")
        return

    converted_files = []

    for filename in os.listdir(directory):
        if filename.lower().endswith(".png"):
            png_path = os.path.join(directory, filename)
            # Create a new filename by replacing .png with .jpg
            jpg_filename = os.path.splitext(filename)[0] + ".jpg"
            jpg_path = os.path.join(directory, jpg_filename)

            try:
                with Image.open(png_path) as img:
                    # Convert image to RGB if it has an alpha channel (transparency)
                    if img.mode == 'RGBA':
                        # Create a new image with a white background
                        background = Image.new('RGB', img.size, (255, 255, 255))
                        background.paste(img, mask=img.split()[3]) # 3 is the alpha channel
                        img_to_save = background
                    else:
                        img_to_save = img.convert('RGB')

                    # Save the image as JPG
                    img_to_save.save(jpg_path, "jpeg", quality=quality)
                    print(f"Converted '{png_path}' to '{jpg_path}'")
                    converted_files.append(png_path)
            except Exception as e:
                print(f"Could not convert {png_path}: {e}")

    if converted_files:
        delete_prompt = input("Do you want to delete the original PNG files? (y/n): ").lower()
        if delete_prompt == 'y':
            for png_file in converted_files:
                try:
                    os.remove(png_file)
                    print(f"Deleted original PNG file: {png_file}")
                except Exception as e:
                    print(f"Could not delete {png_file}: {e}")

# To use this script:
# 1. Make sure you have Pillow installed:
#    pip install Pillow
# 2. Place this script in the directory with your PNG files.
# 3. Run the script from your terminal:
#    python png-to-jpg.py [directory] [--quality N]
#
#    For example:
#    python png-to-jpg.py /path/to/images --quality 85

def main():
    """Parses command-line arguments and runs the conversion."""
    parser = argparse.ArgumentParser(
        description="Convert PNG images to JPG format."
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=".",
        help="Directory containing PNG files. Defaults to the current directory."
    )
    parser.add_argument(
        "--quality",
        type=int,
        default=90,
        help="JPG quality (1-100). Defaults to 90."
    )
    args = parser.parse_args()

    print("Starting PNG to JPG conversion...")
    convert_png_to_jpg(args.directory, args.quality)
    print("Conversion finished.")

if __name__ == "__main__":
    main()