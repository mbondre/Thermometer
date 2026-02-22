"""Make black background of ILMCenterLogo.png transparent."""
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    raise SystemExit("Install Pillow: pip install Pillow")

ASSETS = Path(__file__).resolve().parent / "assets"
LOGO = ASSETS / "ILMCenterLogo.png"
OUT = ASSETS / "ILMCenterLogo.png"

# Pixels darker than this are treated as background and made transparent
BLACK_THRESHOLD = 35

def main():
    if not LOGO.exists():
        raise SystemExit(f"Logo not found: {LOGO}")
    img = Image.open(LOGO)
    img = img.convert("RGBA")
    data = img.getdata()
    new_data = []
    for r, g, b, a in data:
        if r <= BLACK_THRESHOLD and g <= BLACK_THRESHOLD and b <= BLACK_THRESHOLD:
            new_data.append((r, g, b, 0))
        else:
            new_data.append((r, g, b, a))
    img.putdata(new_data)
    img.save(OUT, "PNG")
    print(f"Saved transparent logo to {OUT}")

if __name__ == "__main__":
    main()
