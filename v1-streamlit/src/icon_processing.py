from pathlib import Path
from PIL import Image


def generate_app_icon() -> Path:
    """Convert the project PNG icon into a multi-resolution .ico file."""
    src_dir = Path(__file__).resolve().parent
    png_path = src_dir / "icon" / "spring_change_icon.png"
    ico_path = src_dir / "app_icon.ico"

    if not png_path.exists():
        raise FileNotFoundError(f"Source icon not found: {png_path}")

    img = Image.open(png_path)
    img.save(ico_path, sizes=[(16, 16), (32, 32), (48, 48), (256, 256)])
    return ico_path


if __name__ == "__main__":
    output = generate_app_icon()
    print(f"Generated icon: {output}")
