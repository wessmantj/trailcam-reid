from trailcam.device import get_device


def test_get_device_returns_valid_type():
    assert get_device().type in {"cuda", "mps", "cpu"}
