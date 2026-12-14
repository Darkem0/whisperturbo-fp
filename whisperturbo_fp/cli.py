"""CLI entry point for whisperturbo-fp."""
from __future__ import annotations

import argparse
import json
import sys

from . import DEFAULT_MODEL_ID, WhisperTurboFP


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="whisperturbo-fp",
        description="Transcribe Turkish audio with WhisperTurbo-FP (Large-v3 Turbo).",
    )
    parser.add_argument("audio_file", help="Path to audio file (wav, mp3, ogg, flac, etc.)")
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL_ID,
        help=f"Hugging Face repo ID or local model directory (default: {DEFAULT_MODEL_ID})",
    )
    parser.add_argument("--beam", type=int, default=5, help="Beam size (default: 5)")
    parser.add_argument("--length-penalty", type=float, default=1.05, help="Length penalty (default: 1.05)")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args(argv)

    asr = WhisperTurboFP(model_id=args.model)
    text = asr.transcribe(args.audio_file, beam=args.beam, length_penalty=args.length_penalty)
    if args.json:
        print(json.dumps({"audio": args.audio_file, "model": args.model, "text": text}, ensure_ascii=False))
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
