"""Device selection helper: prefer CUDA (Colab), then MPS (M3 Mac), then CPU.

All code should pull its device from here so the same code runs on the laptop and
on Colab unchanged.
"""

import torch


def get_device() -> torch.device:
    """Return the best available device: cuda -> mps -> cpu."""
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")
