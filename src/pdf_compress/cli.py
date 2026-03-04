import argparse
import sys
from pathlib import Path

from pdf_compress import compress_pdf


def format_size(size_bytes: float) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compress PDF files to reduce file size",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("input", help="Input PDF file")
    parser.add_argument("-o", "--output", help="Output PDF file")
    parser.add_argument(
        "-q",
        "--quality",
        choices=["low", "medium", "high", "maximum"],
        default="medium",
        help="Compression quality (default: medium)",
    )

    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file '{input_path}' not found", file=sys.stderr)
        return 1

    if not input_path.suffix.lower() == ".pdf":
        print("Error: Input file must be a PDF", file=sys.stderr)
        return 1

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = input_path.with_stem(f"{input_path.stem}_compressed")

    try:
        result = compress_pdf(
            str(input_path),
            str(output_path),
            quality=args.quality,
        )

        print(f"Pages: {result['page_count']}")
        print(f"Original size:  {format_size(result['original_size'])}")
        print(f"Compressed size: {format_size(result['compressed_size'])}")
        print(f"Reduction: {result['reduction_percent']}%")
        print(str(output_path))

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
