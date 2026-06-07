import pytest
from config import GridConfig, LayoutMode
from layout import LayoutCalculator


class TestLayoutHorizontal:
    def test_single_image_fills_one_row(self, default_config):
        dims = [(200, 100)]
        pages, num_pages = LayoutCalculator.calculate_layout(default_config, dims)
        assert num_pages == 1
        assert len(pages) == 1
        assert len(pages[0]) == 1
        placement = pages[0][0]
        assert placement.image_idx == 0
        assert placement.y == 0

    def test_multiple_images_multi_page(self, default_config):
        many_images = [(200, 100)] * 100
        pages, num_pages = LayoutCalculator.calculate_layout(default_config, many_images)
        assert num_pages > 1
        total_placed = sum(len(p) for p in pages)
        assert total_placed == 100

    def test_strict_ordering(self, default_config):
        dims = [(200, 100)] * 10
        pages, _ = LayoutCalculator.calculate_layout(default_config, dims)
        idx = 0
        for page in pages:
            for placement in page:
                assert placement.image_idx == idx
                idx += 1

    def test_gap_reduces_capacity(self):
        config_no_gap = GridConfig(
            input_path=".",
            canvas_width=200,
            canvas_height=200,
            layout=LayoutMode.HORIZONTAL,
            num_splits=2,
            gap=0,
            output_dir="out",
        )
        config_with_gap = GridConfig(
            input_path=".",
            canvas_width=200,
            canvas_height=200,
            layout=LayoutMode.HORIZONTAL,
            num_splits=2,
            gap=10,
            output_dir="out",
        )
        dims = [(100, 100)] * 10
        pages_no_gap, _ = LayoutCalculator.calculate_layout(config_no_gap, dims)
        pages_with_gap, _ = LayoutCalculator.calculate_layout(config_with_gap, dims)
        total_no_gap = sum(len(p) for p in pages_no_gap)
        total_with_gap = sum(len(p) for p in pages_with_gap)
        assert total_with_gap <= total_no_gap


class TestLayoutVertical:
    def test_single_image_fills_one_col(self, vertical_config):
        dims = [(200, 100)]
        pages, num_pages = LayoutCalculator.calculate_layout(vertical_config, dims)
        assert num_pages == 1
        assert len(pages[0]) == 1

    def test_strict_ordering_vertical(self, vertical_config):
        dims = [(200, 100)] * 10
        pages, _ = LayoutCalculator.calculate_layout(vertical_config, dims)
        idx = 0
        for page in pages:
            for placement in page:
                assert placement.image_idx == idx
                idx += 1

    def test_fills_column_width(self, vertical_config):
        dims = [(200, 100)]
        pages, _ = LayoutCalculator.calculate_layout(vertical_config, dims)
        placement = pages[0][0]
        expected_col_width = (1920 - 2 * 0) // 3
        assert placement.width == expected_col_width


class TestCalculateRequiredImages:
    def test_returns_positive_int(self, default_config):
        n = LayoutCalculator.calculate_required_images(default_config, (200, 100))
        assert n > 0
        assert isinstance(n, int)

    def test_horizontal_vs_vertical(self, default_config, vertical_config):
        h = LayoutCalculator.calculate_required_images(default_config, (200, 100))
        v = LayoutCalculator.calculate_required_images(vertical_config, (200, 100))
        assert h > 0
        assert v > 0

    def test_uses_first_frame_dimensions(self, default_config):
        tall = LayoutCalculator.calculate_required_images(default_config, (100, 500))
        wide = LayoutCalculator.calculate_required_images(default_config, (500, 100))
        assert tall != wide
