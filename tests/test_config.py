from pathlib import Path
import pytest
from config import GridConfig, LayoutMode


class TestGridConfig:
    def test_valid_config(self):
        config = GridConfig(
            input_path=Path("."),
            canvas_width=1920,
            canvas_height=1080,
            layout=LayoutMode.HORIZONTAL,
            num_splits=3,
            gap=10,
            output_dir=Path("out"),
            max_size=500,
            background_color=(255, 255, 255),
        )
        assert config.canvas_width == 1920
        assert config.canvas_height == 1080
        assert config.layout == LayoutMode.HORIZONTAL
        assert config.num_splits == 3
        assert config.gap == 10
        assert config.max_size == 500
        assert config.background_color == (255, 255, 255)

    def test_zero_width_raises(self):
        with pytest.raises(ValueError, match="width and height must be positive"):
            GridConfig(
                input_path=Path("."),
                canvas_width=0,
                canvas_height=1080,
                layout=LayoutMode.HORIZONTAL,
                num_splits=3,
                gap=0,
                output_dir=Path("out"),
            )

    def test_zero_height_raises(self):
        with pytest.raises(ValueError, match="width and height must be positive"):
            GridConfig(
                input_path=Path("."),
                canvas_width=1920,
                canvas_height=0,
                layout=LayoutMode.HORIZONTAL,
                num_splits=3,
                gap=0,
                output_dir=Path("out"),
            )

    def test_negative_splits_raises(self):
        with pytest.raises(ValueError, match="splits must be positive"):
            GridConfig(
                input_path=Path("."),
                canvas_width=1920,
                canvas_height=1080,
                layout=LayoutMode.HORIZONTAL,
                num_splits=0,
                gap=0,
                output_dir=Path("out"),
            )

    def test_negative_gap_raises(self):
        with pytest.raises(ValueError, match="Gap cannot be negative"):
            GridConfig(
                input_path=Path("."),
                canvas_width=1920,
                canvas_height=1080,
                layout=LayoutMode.HORIZONTAL,
                num_splits=3,
                gap=-1,
                output_dir=Path("out"),
            )

    def test_negative_max_size_raises(self):
        with pytest.raises(ValueError, match="Max size must be positive"):
            GridConfig(
                input_path=Path("."),
                canvas_width=1920,
                canvas_height=1080,
                layout=LayoutMode.HORIZONTAL,
                num_splits=3,
                gap=0,
                output_dir=Path("out"),
                max_size=-1,
            )
