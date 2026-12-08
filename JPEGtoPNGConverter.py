import os
from PIL import Image, ImageFilter, ImageOps


def collect_jpeg_files(input_path: str) -> list[str]:
    """Return a sorted list of JPEG file paths from a single file or directory."""
    cleaned_path = os.path.abspath(
        os.path.expanduser(input_path.strip().strip('"').strip("'"))
    )

    if os.path.isfile(cleaned_path):
        if cleaned_path.lower().endswith((".jpg", ".jpeg")):
            return [cleaned_path]
        raise ValueError(f"Selected file is not a JPEG (.jpg/.jpeg): {cleaned_path}")

    if os.path.isdir(cleaned_path):
        jpeg_files = [
            os.path.join(cleaned_path, entry)
            for entry in sorted(os.listdir(cleaned_path))
            if os.path.isfile(os.path.join(cleaned_path, entry))
            and entry.lower().endswith((".jpg", ".jpeg"))
        ]
        if not jpeg_files:
            raise FileNotFoundError(f"No JPEG files found in folder: {cleaned_path}")
        return jpeg_files

    raise FileNotFoundError(f"Input path does not exist: {cleaned_path}")


def resolve_output_folder(raw_output_dir: str, raw_subfolder: str) -> str:
    """Resolve the final PNG output directory, creating a subfolder if requested."""
    base_dir = os.path.abspath(
        os.path.expanduser(raw_output_dir.strip().strip('"').strip("'"))
    )
    subfolder = raw_subfolder.strip().strip('"').strip("'").strip("/\\")

    final_dir = os.path.join(base_dir, subfolder) if subfolder else base_dir
    os.makedirs(final_dir, exist_ok=True)
    return final_dir


def apply_effect(img: Image.Image, effect: str) -> Image.Image:
    """Apply a basic visual effect to a Pillow Image."""
    effect = effect.strip().lower()

    if effect in ("", "none", "0"):
        return img
    if effect in ("grayscale", "gray", "bw", "1"):
        return ImageOps.grayscale(img).convert("RGB")
    if effect in ("blur", "2"):
        return img.filter(ImageFilter.GaussianBlur(radius=2))
    if effect in ("sharpen", "3"):
        return img.filter(ImageFilter.SHARPEN)
    if effect in ("contour", "4"):
        return img.filter(ImageFilter.CONTOUR)
    if effect in ("invert", "5"):
        rgb_img = img.convert("RGB")
        return ImageOps.invert(rgb_img)

    print(f"Unknown effect '{effect}', skipping effect.")
    return img


def ask_effect_choice() -> str:
    """Prompt once for the effect to apply during conversion."""
    print("\nAvailable effects:")
    print("  none (or Enter) - No effect")
    print("  grayscale      - Convert to black and white")
    print("  blur           - Soft Gaussian blur")
    print("  sharpen        - Enhance edge sharpness")
    print("  contour        - Sketch-like edge outline")
    print("  invert         - Invert colors")
    return input("Choose an effect: ").strip()


def convert_jpegs_to_png() -> None:
    raw_input_path = input("Enter JPEG file or folder path: ").strip()
    raw_output_dir = input("Enter main output folder path for PNG files: ").strip()
    raw_subfolder = input(
        "Enter subfolder name to create inside main folder (or press Enter to save directly in main folder): "
    ).strip()

    jpeg_files = collect_jpeg_files(raw_input_path)
    output_dir = resolve_output_folder(raw_output_dir, raw_subfolder)
    print(f"Saving PNG files to: {output_dir}")

    # Ask resize & effect settings once and apply to all selected images
    ask_resize = input("Do you want to resize the image(s)? [y/N]: ").strip().lower() == "y"
    resize_mode = ""
    target_w = 0
    scale_pct = 100.0

    if ask_resize:
        print("Resize by:")
        print("  1 - Target width in pixels (keeps aspect ratio)")
        print("  2 - Percentage (e.g., 50 for half size)")
        resize_mode = input("Select [1/2]: ").strip()
        if resize_mode == "2":
            scale_pct = float(input("Enter scale percentage (e.g., 50): ").strip())
            if scale_pct <= 0:
                raise ValueError("Scale percentage must be greater than 0.")
        else:
            target_w = int(input("Enter target width in pixels: ").strip())
            if target_w <= 0:
                raise ValueError("Target width must be greater than 0.")

    effect = ask_effect_choice()

    converted_count = 0
    for src_path in jpeg_files:
        base_name = os.path.splitext(os.path.basename(src_path))[0]
        dst_path = os.path.join(output_dir, f"{base_name}.png")

        with Image.open(src_path) as raw_img:
            img = ImageOps.exif_transpose(raw_img).convert("RGB")

            if ask_resize:
                if resize_mode == "2":
                    new_w = max(1, int(round(img.width * (scale_pct / 100.0))))
                    new_h = max(1, int(round(img.height * (scale_pct / 100.0))))
                else:
                    ratio = target_w / img.width
                    new_w = target_w
                    new_h = max(1, int(round(img.height * ratio)))
                img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)

            img = apply_effect(img, effect)
            img.save(dst_path, format="PNG")
            converted_count += 1
            print(f"Saved: {dst_path}")

    print(f"\nDone! Converted {converted_count} file(s) to '{output_dir}'.")


if __name__ == "__main__":
    try:
        convert_jpegs_to_png()
    except Exception as exc:
        print(f"Error: {exc}")