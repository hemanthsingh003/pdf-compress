# PDF Compress

A CLI tool to compress PDF files and reduce file size while maintaining quality.

## Features

- Compress PDF files to reduce size
- Multiple quality options (low, medium, high, maximum)
- Shows original size, compressed size, and reduction percentage

## Installation

### Quick Install (macOS/Linux/Windows)

```bash
pipx install git+https://github.com/hemanthsingh003/pdf-compress.git
```

### Requirements

- Python 3.10 or higher
- [pipx](https://pipx.pypa.io/) (install via: `python -m pip install pipx`)

### Uninstall

```bash
pipx uninstall pdf-compress
```

## Usage

```bash
pdf-compress <input.pdf> [-o output.pdf] [-q quality]
```

### Arguments

| Argument | Description |
|----------|-------------|
| `input` | Input PDF file |
| `-o, --output` | Output PDF file (default: input_compressed.pdf) |
| `-q, --quality` | Compression quality: low, medium, high, maximum (default: medium) |

### Examples

Compress with default settings:
```bash
pdf-compress large.pdf
```

Compress with maximum compression:
```bash
pdf-compress large.pdf -q maximum
```

Custom output file:
```bash
pdf-compress large.pdf -o optimized.pdf -q high
```

## Project Structure

```
pdf-compress/
├── pyproject.toml          # Project metadata and dependencies
├── README.md               # This file
└── src/
    └── pdf_compress/
        ├── __init__.py     # Package entry point
        ├── cli.py          # CLI logic
        └── compress.py     # Core functionality
```

## License

MIT License
