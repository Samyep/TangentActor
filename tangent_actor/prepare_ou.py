"""Fetch the original inputs for the optional 100-dimensional OU/GMM benchmark."""

from hashlib import sha256
from io import BytesIO
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

import numpy as np
import torch


REVISION = "e8616c2f531c9f95299b246a13c1180b8f02822a"
ORIGIN = f"https://raw.githubusercontent.com/DeepOptimalControl/DeepPicardIteration/{REVISION}/scripts/hjb"
TENSORS = {
    "mean": ("mean_100d_ms=1.0_vs=2.0_5.pt", "c1e043e7f78339bdeed3bda571333fbb92c05bf53d586cce25b9cc549be54069"),
    "pi": ("pi_100d_ms=1.0_vs=2.0_5.pt", "fb27a13c2af0f5650dd33c7c8c3081e6a4ed0dee47586daa55f84a2fd98468b1"),
}


def cache_path():
    directory = os.environ.get("TANGENT_ACTOR_DATA_DIR")
    root = Path(directory).expanduser() if directory else Path.home() / ".cache" / "tangent-actor"
    return root / "ou_gmm_d100.npz"


def prepare():
    arrays = {}
    for key, (name, digest) in TENSORS.items():
        with urlopen(f"{ORIGIN}/{name}", timeout=30) as response:
            content = response.read(65536)
        if sha256(content).hexdigest() != digest:
            raise ValueError(f"{name}: SHA-256 differs from the pinned upstream input")
        tensor = torch.load(BytesIO(content), map_location="cpu", weights_only=True)
        arrays[key] = tensor.double().numpy()

    target = cache_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, suffix=".npz", delete=False) as tmp:
        temporary = Path(tmp.name)
    try:
        np.savez_compressed(temporary, dimension=np.int64(100), mean=arrays["mean"],
                            pi=arrays["pi"], variance_diagonal=np.full((5, 100), 2.0),
                            constructor_seed=np.int64(-1))
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
    return target


if __name__ == "__main__":
    print(prepare())
