import io
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, NumberObject
from PIL import Image


def compress_pdf(
    input_path: str,
    output_path: str,
    quality: str = "medium",
    dpi: int = 150,
) -> dict[str, int]:
    reader = PdfReader(input_path)
    writer = PdfWriter(clone_from=reader)

    original_size = Path(input_path).stat().st_size

    quality_settings: dict[str, dict[str, int]] = {
        "low": {"dpi": 72, "jpeg_quality": 50},
        "medium": {"dpi": 120, "jpeg_quality": 70},
        "high": {"dpi": 150, "jpeg_quality": 85},
        "maximum": {"dpi": 200, "jpeg_quality": 95},
    }

    settings = quality_settings.get(quality, quality_settings["medium"])

    for page in writer.pages:
        page.compress_content_streams(level=9)

        if "/XObject" in page["/Resources"]:
            xobjects = page["/Resources"]["/XObject"].get_object()
            for obj_name in xobjects:
                obj = xobjects[obj_name]
                subtype = obj.get("/Subtype")
                if subtype and str(subtype) == "/Image":
                    try:
                        img_data = obj.get_data()
                        img = Image.open(io.BytesIO(img_data))

                        if img.mode == "RGBA":
                            img = img.convert("RGB")

                        output = io.BytesIO()
                        img.save(
                            output,
                            format="JPEG",
                            quality=settings["jpeg_quality"],
                            optimize=True,
                        )
                        obj[NameObject("/Filter")] = NameObject("/DCTDecode")
                        obj[NameObject("/ColorSpace")] = NameObject("/DeviceRGB")
                        obj._data = output.getvalue()

                        new_img = Image.open(io.BytesIO(output.getvalue()))
                        new_width, new_height = new_img.size
                        obj[NameObject("/Width")] = NumberObject(new_width)
                        obj[NameObject("/Height")] = NumberObject(new_height)
                    except Exception as e:
                        print(f"Warning: Failed to compress image: {e}")

    with open(output_path, "wb") as f:
        writer.write(f)

    compressed_size = Path(output_path).stat().st_size

    return {
        "original_size": original_size,
        "compressed_size": compressed_size,
        "reduction_percent": int((1 - compressed_size / original_size) * 100),
        "page_count": len(reader.pages),
    }
