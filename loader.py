import json
from pathlib import Path

from safetensors.torch import load_file

model_dir = Path(__file__).parent / "weights" / "qwen3-0.6b"

# config.json -> dict of hyperparameters
with open(model_dir / "config.json") as f:
    config = json.load(f)

# model.safetensors -> dict of {name: tensor}
weights = load_file(str(model_dir / "model.safetensors"))

print("--- config ---")
for key, value in config.items():
    print(f"{key}: {value}")

print(f"\n--- weights ({len(weights)} tensors) ---")
total = 0
for name, tensor in weights.items():
    print(f"{name}: {tuple(tensor.shape)} {tensor.dtype}")
    total += tensor.numel()

print(f"\ntotal parameters: {total:,}")
