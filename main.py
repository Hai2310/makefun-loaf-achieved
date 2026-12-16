import os

ASSET_NAME = "loaf.jpg"
MAX_BYTES = 1_048_576


def load_verified_image(src_path: str) -> bytes:
    with open(src_path, "rb") as f:
        data = f.read()
    if not data or len(data) > MAX_BYTES:
        raise ValueError(f"Image size out of bounds: {len(data)} bytes")
    is_jpeg = data.startswith(b"\xff\xd8\xff")
    is_png = data.startswith(b"\x89PNG\r\n\x1a\n")
    if not (is_jpeg or is_png):
        raise ValueError("Unsupported image format")
    return data


def main() -> None:
    base_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(base_dir, "assets", ASSET_NAME)
    data = load_verified_image(src_path)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
