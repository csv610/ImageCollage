from pathlib import Path
from PIL import Image
import pytest

from config import GridConfig, LayoutMode


@pytest.fixture
def default_config():
    return GridConfig(
        input_path=Path("."),
        canvas_width=1920,
        canvas_height=1080,
        layout=LayoutMode.HORIZONTAL,
        num_splits=3,
        gap=0,
        output_dir=Path("test_output"),
        max_size=None,
        background_color=(255, 255, 255),
    )


@pytest.fixture
def vertical_config():
    return GridConfig(
        input_path=Path("."),
        canvas_width=1920,
        canvas_height=1080,
        layout=LayoutMode.VERTICAL,
        num_splits=3,
        gap=0,
        output_dir=Path("test_output"),
        max_size=None,
        background_color=(255, 255, 255),
    )


@pytest.fixture
def sample_image():
    return Image.new("RGB", (200, 100), (255, 0, 0))


@pytest.fixture
def sample_image_path(tmp_path):
    img = Image.new("RGB", (200, 100), (255, 0, 0))
    path = tmp_path / "test_img.jpg"
    img.save(path)
    return path


@pytest.fixture
def image_dir(tmp_path):
    for i, (w, h) in enumerate([(200, 100), (300, 150), (400, 200), (250, 125)]):
        img = Image.new("RGB", (w, h), (255, 0, 0))
        img.save(tmp_path / f"img_{i:03d}.jpg")
    return tmp_path
