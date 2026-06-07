from pathlib import Path
from PIL import Image
from typing import List, Tuple


class ImageProcessor:
    """Handles image loading, resizing, and cropping"""

    @staticmethod
    def load_images(input_path: Path) -> List[Path]:
        """Load image paths from directory, sorted by filename"""
        if not input_path.is_dir():
            raise ValueError(f"{input_path} is not a directory")

        supported_formats = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
        image_paths = [
            p for p in sorted(input_path.iterdir())
            if p.suffix.lower() in supported_formats
        ]

        if not image_paths:
            raise ValueError(f"No images found in {input_path}")

        return image_paths

    @staticmethod
    def load_image(image_path: Path) -> Image.Image:
        """Load a single image"""
        img = Image.open(image_path)
        if img.mode == 'RGBA':
            # Convert RGBA to RGB
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])
            return background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        return img

    @staticmethod
    def resize_and_crop(
        image: Image.Image,
        target_width: int,
        target_height: int,
        max_size: int = None
    ) -> Image.Image:
        resized = image.resize((target_width, target_height), Image.Resampling.LANCZOS)
        if max_size is not None and target_height > max_size:
            top = (target_height - max_size) // 2
            resized = resized.crop((0, top, target_width, top + max_size))
        return resized

    @staticmethod
    def get_image_dimensions(image_path: Path) -> Tuple[int, int]:
        """Get image dimensions without loading full image"""
        img = Image.open(image_path)
        dimensions = img.size
        img.close()
        return dimensions
