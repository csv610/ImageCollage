from PIL import Image
import pytest
from image_processor import ImageProcessor


class TestResizeAndCrop:
    def test_resize_exact(self):
        img = Image.new("RGB", (200, 100), (255, 0, 0))
        result = ImageProcessor.resize_and_crop(img, 100, 50)
        assert result.size == (100, 50)

    def test_resize_and_crop_height(self):
        img = Image.new("RGB", (200, 100), (255, 0, 0))
        result = ImageProcessor.resize_and_crop(img, 100, 200, max_size=50)
        assert result.size == (100, 50)

    def test_no_crop_when_within_max_size(self):
        img = Image.new("RGB", (200, 100), (255, 0, 0))
        result = ImageProcessor.resize_and_crop(img, 100, 50, max_size=100)
        assert result.size == (100, 50)

    def test_no_max_size_no_crop(self):
        img = Image.new("RGB", (200, 100), (255, 0, 0))
        result = ImageProcessor.resize_and_crop(img, 100, 200)
        assert result.size == (100, 200)

    def test_crop_center_vertical(self):
        img = Image.new("RGB", (100, 100), (255, 0, 0))
        img.paste((0, 255, 0), (0, 0, 100, 25))
        img.paste((0, 0, 255), (0, 75, 100, 100))
        result = ImageProcessor.resize_and_crop(img, 100, 100, max_size=50)
        assert result.size == (100, 50)

    def test_max_size_boundary(self):
        img = Image.new("RGB", (200, 100), (255, 0, 0))
        result = ImageProcessor.resize_and_crop(img, 100, 50, max_size=50)
        assert result.size == (100, 50)


class TestLoadImage:
    def test_load_image_rgb(self, sample_image_path):
        img = ImageProcessor.load_image(sample_image_path)
        assert img.mode == "RGB"
        assert img.size == (200, 100)

    def test_load_image_rgba(self, tmp_path):
        rgba = Image.new("RGBA", (100, 100), (255, 0, 0, 128))
        path = tmp_path / "rgba.png"
        rgba.save(path)
        img = ImageProcessor.load_image(path)
        assert img.mode == "RGB"

    def test_load_images_from_dir(self, image_dir):
        paths = ImageProcessor.load_images(image_dir)
        assert len(paths) == 4
        assert all(p.suffix == ".jpg" for p in paths)

    def test_load_images_empty_dir(self, tmp_path):
        with pytest.raises(ValueError, match="No images found"):
            ImageProcessor.load_images(tmp_path)

    def test_get_image_dimensions(self, sample_image_path):
        w, h = ImageProcessor.get_image_dimensions(sample_image_path)
        assert w == 200
        assert h == 100
