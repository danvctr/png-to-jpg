# PNG to JPG Converter

A simple Python script to convert PNG images to JPG, and then remove the successfully converted files.

## Description

This script will scan a directory for PNG files and convert them to JPG files, saving them in the same directory. You can specify the directory and the quality of the output JPG files.

## Installation

1.  Make sure you have Python 3 installed on your system.
2.  You will need the `Pillow` library. You can install it using pip:
    ```bash
    pip install Pillow
    ```

## Usage

You can run the script from the command line, optionally providing a directory and a quality setting.

```bash
python png-to-jpg.py [directory] [--quality N]
```

-   `directory`: The path to the directory containing the PNG files. If not provided, it defaults to the current directory.
-   `--quality N`: An integer from 1 to 100 to set the quality of the output JPG file. The default is 90.

### Examples

-   To convert all PNG files in the current directory with the default quality:
    ```bash
    python png-to-jpg.py
    ```
-   To convert all PNG files in a specific directory (`/home/user/images`):
    ```bash
    python png-to-jpg.py /home/user/images
    ```
-   To convert files in a specific directory with a quality of 85:
    ```bash
    python png-to-jpg.py /home/user/images --quality 85
    ```
