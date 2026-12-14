"""Transcribe the packaged clip on Apple Silicon Metal."""
import argparse
import json
from pathlib import Path
import platform
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("model", type=Path)
parser.add_argument("audio", type=Path)
args = parser.parse_args()
if platform.system() != "Darwin" or platform.machine() != "arm64":
    parser.error("This check requires Apple Silicon macOS")

import mlx.core as mx
import mlx_whisper

if not mx.metal.is_available():
    parser.error("MLX Metal is unavailable")
mx.set_default_device(mx.gpu)
config = json.loads((args.model / "config.json").read_text())
if (config["n_audio_layer"], config["n_text_layer"]) != (32, 4):
    parser.error("Expected Whisper Large-v3 Turbo with 32 encoder and 4 decoder layers")
hypothesis = mlx_whisper.transcribe(
    str(args.audio), path_or_hf_repo=str(args.model.resolve()),
    language="tr", temperature=0.0,
)["text"].strip()
reference = args.audio.with_suffix(".txt").read_text().strip()


def words(value):
    return re.findall(r"[^\W_]+", value.translate(str.maketrans("Iİ", "ıi")).lower())


exact = words(reference) == words(hypothesis)
print(json.dumps({"backend": "mlx-metal", "text": hypothesis, "normalized_exact": exact}, ensure_ascii=False))
raise SystemExit(0 if exact else 1)
