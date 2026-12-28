from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "og-image.png"


def font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main() -> None:
    image = Image.new("RGB", (1200, 630), "#F8FAFC")
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((48, 48, 1152, 582), radius=28, fill="#FFFFFF", outline="#E2E8F0", width=2)
    draw.rounded_rectangle((88, 96, 156, 164), radius=16, fill="#1D4ED8")
    draw.text((104, 112), "AA", fill="#FFFFFF", font=font(28, True))
    draw.text((180, 108), "Andrapalli Atchyutarao", fill="#0F172A", font=font(46, True))
    draw.text((180, 168), "Data Engineer | Azure & GCP | Data Orchestration", fill="#1D4ED8", font=font(26, True))
    draw.text((88, 230), "Python  ·  SQL  ·  PySpark  ·  Dagster  ·  Apache Airflow", fill="#475569", font=font(22))

    nodes = [
        (88, 340, "Sources"),
        (268, 340, "Ingest"),
        (448, 340, "Storage"),
        (628, 340, "Transform"),
        (808, 340, "Orchestrate"),
        (988, 340, "Report"),
    ]
    for index, (x, y, label) in enumerate(nodes):
        fill = "#EFF6FF" if index % 2 else "#FFFFFF"
        outline = "#1D4ED8" if index % 2 else "#0891B2"
        draw.rounded_rectangle((x, y, x + 140, y + 78), radius=14, fill=fill, outline=outline, width=2)
        draw.text((x + 70, y + 39), label, fill="#0F172A", font=font(18, True), anchor="mm")
        if index < len(nodes) - 1:
            draw.line((x + 140, y + 39, x + 180, y + 39), fill="#0891B2", width=3)
    draw.text((88, 470), "Cloud data platforms and reliable pipeline delivery", fill="#475569", font=font(22))
    image.save(OUTPUT, "PNG")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()
