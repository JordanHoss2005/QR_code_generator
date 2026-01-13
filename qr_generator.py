"""
QR Code Generator - Convert links into QR codes

INSTALLATION:
    pip install qrcode[pil]

USAGE FROM TERMINAL:

    Basic usage (creates qr_code.png):
        python qr_generator.py "https://www.example.com"

    Specify custom output filename:
        python qr_generator.py "https://www.example.com" -o my_qr.png

    Customize size and border:
        python qr_generator.py "https://www.example.com" -o my_qr.png -s 15 -b 5

    Get help:
        python qr_generator.py --help

USAGE FROM PYTHON:

    from qr_generator import generate_qr_code

    # Generate QR code with default settings
    generate_qr_code("https://www.example.com")

    # Generate with custom filename
    generate_qr_code("https://www.example.com", output_filename="example_qr.png")

    # Generate with all custom parameters
    generate_qr_code(
        "https://www.example.com",
        output_filename="custom_qr.png",
        size=15,
        border=5
    )

OPTIONS:
    link              : The URL or text to encode in the QR code (required)
    -o, --output      : Output filename (default: qr_code.png)
    -s, --size        : Size of each box in pixels (default: 10)
    -b, --border      : Border size in boxes (default: 4)

EXAMPLES:
    python qr_generator.py "https://github.com" -o github.png
    python qr_generator.py "Hello World" -o hello.png -s 12 -b 3
    python qr_generator.py "mailto:test@example.com" -o email.png
"""

import qrcode
import argparse


def generate_qr_code(link, output_filename=None, size=10, border=4):
    """
    Generate a QR code from a link and save it as an image.

    Args:
        link (str): The URL or text to encode
        output_filename (str): Output file path (default: qr_code.png)
        size (int): Size of each box in pixels (default: 10)
        border (int): Border size in boxes (default: 4)

    Returns:
        str: Path to the generated QR code image
    """
    if output_filename is None:
        output_filename = "qr_code.png"

    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=size,
        border=border,
    )

    # Add data and generate
    qr.add_data(link)
    qr.make(fit=True)

    # Create image
    img = qr.make_image(fill_color="black", back_color="white")

    # Save image
    img.save(output_filename)
    print(f"QR code generated: {output_filename}")

    return output_filename


def main():
    parser = argparse.ArgumentParser(
        description="Generate QR codes from links"
    )
    parser.add_argument(
        "link",
        help="URL or text to encode in QR code"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output filename (default: qr_code.png)",
        default="qr_code.png"
    )
    parser.add_argument(
        "-s", "--size",
        type=int,
        default=10,
        help="Size of each box in pixels (default: 10)"
    )
    parser.add_argument(
        "-b", "--border",
        type=int,
        default=4,
        help="Border size in boxes (default: 4)"
    )

    args = parser.parse_args()

    generate_qr_code(
        args.link,
        output_filename=args.output,
        size=args.size,
        border=args.border
    )


if __name__ == "__main__":
    main()
