from pathlib import Path
from PIL import Image
from config import GridConfig, LayoutMode
from layout import LayoutCalculator


class TestEndToEnd:
    def test_generate_single_page(self, image_dir, tmp_path):
        config = GridConfig(
            input_path=image_dir,
            canvas_width=1920,
            canvas_height=1080,
            layout=LayoutMode.HORIZONTAL,
            num_splits=3,
            gap=10,
            output_dir=tmp_path / "output",
            max_size=None,
            background_color=(255, 255, 255),
        )
        from image_processor import ImageProcessor

        image_paths = ImageProcessor.load_images(image_dir)
        dimensions = [ImageProcessor.get_image_dimensions(p) for p in image_paths]
        pages_placements, num_pages = LayoutCalculator.calculate_layout(config, dimensions)
        assert num_pages >= 1
        image_idx = 0
        for page_placements in pages_placements:
            page = Image.new("RGB", (config.canvas_width, config.canvas_height), config.background_color)
            for placement in page_placements:
                img = ImageProcessor.load_image(image_paths[placement.image_idx])
                resized = ImageProcessor.resize_and_crop(
                    img, placement.width, placement.height, config.max_size
                )
                page.paste(resized, (placement.x, placement.y))
                img.close()
            assert page.size == (1920, 1080)

    def test_max_size_crops_height(self, image_dir, tmp_path):
        config = GridConfig(
            input_path=image_dir,
            canvas_width=1920,
            canvas_height=1080,
            layout=LayoutMode.HORIZONTAL,
            num_splits=3,
            gap=0,
            output_dir=tmp_path / "output",
            max_size=50,
            background_color=(255, 255, 255),
        )
        from image_processor import ImageProcessor

        image_paths = ImageProcessor.load_images(image_dir)
        dimensions = [ImageProcessor.get_image_dimensions(p) for p in image_paths]
        pages_placements, _ = LayoutCalculator.calculate_layout(config, dimensions)

        for page_placements in pages_placements:
            for placement in page_placements:
                img = ImageProcessor.load_image(image_paths[placement.image_idx])
                result = ImageProcessor.resize_and_crop(
                    img, placement.width, placement.height, config.max_size
                )
                assert result.size[0] == placement.width
                assert result.size[1] == min(placement.height, 50)
                img.close()

    def test_images_sorted_alphabetically(self, tmp_path):
        for name in ["z.png", "a.png", "m.png"]:
            img = Image.new("RGB", (100, 100), (255, 0, 0))
            img.save(tmp_path / name)
        from image_processor import ImageProcessor

        paths = ImageProcessor.load_images(tmp_path)
        names = [p.name for p in paths]
        assert names == ["a.png", "m.png", "z.png"]
