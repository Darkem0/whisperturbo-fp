"""WhisperTurbo-FP: Fast & accurate Turkish Whisper Large-v3 Turbo ASR."""
from __future__ import annotations

import math
import os
from pathlib import Path
from typing import Optional

import numpy as np
import soundfile as sf
import torch
from scipy.signal import resample_poly
from transformers import WhisperForConditionalGeneration, WhisperProcessor

DEFAULT_MODEL_ID = os.environ.get("WHISPERTURBO_FP_MODEL", "darkem0/whisperturbo-fp")
TARGET_SR = 16000


class WhisperTurboFP:
    """Wrapper around Whisper Large-v3 Turbo fine-tuned for Turkish ASR."""

    def __init__(
        self,
        model_id: str = DEFAULT_MODEL_ID,
        device: Optional[str] = None,
        dtype: Optional[torch.dtype] = None,
    ) -> None:
        self.model_id = str(model_id)
        if device is None:
            device = "cuda" if torch.cuda.is_available() else "cpu"
        self.device = device
        if dtype is None:
            dtype = torch.float16 if device.startswith("cuda") else torch.float32
        self.dtype = dtype

        self.processor = WhisperProcessor.from_pretrained(self.model_id)
        self.model = (
            WhisperForConditionalGeneration.from_pretrained(self.model_id, torch_dtype=self.dtype)
            .to(self.device)
            .eval()
        )
        self.model.generation_config.language = None
        self.model.generation_config.task = None
        self.model.generation_config.forced_decoder_ids = None

    @torch.inference_mode()
    def transcribe(
        self,
        audio_path: str | Path,
        beam: int = 5,
        length_penalty: float = 1.05,
        max_new_tokens: int = 240,
    ) -> str:
        wave, sr = sf.read(str(audio_path), dtype="float32")
        if wave.ndim > 1:
            wave = wave.mean(axis=1)
        if sr != TARGET_SR:
            g = math.gcd(TARGET_SR, int(sr))
            wave = resample_poly(wave, TARGET_SR // g, int(sr) // g).astype(np.float32)

        extractor = self.processor.feature_extractor
        long_form = len(wave) > extractor.n_samples
        feats = extractor(
            [wave],
            sampling_rate=TARGET_SR,
            return_tensors="pt",
            return_attention_mask=True,
            truncation=not long_form,
            padding="longest" if long_form else "max_length",
        )
        out = self.model.generate(
            input_features=feats.input_features.to(self.device, dtype=self.dtype),
            attention_mask=feats.attention_mask.to(self.device),
            language="tr",
            task="transcribe",
            num_beams=beam,
            do_sample=False,
            length_penalty=length_penalty,
            max_new_tokens=max_new_tokens,
            return_timestamps=True if long_form else None,
            return_segments=long_form,
        )
        if long_form:
            segments = out["segments"][0]
            texts = self.processor.tokenizer.batch_decode(
                [segment["tokens"] for segment in segments], skip_special_tokens=True
            )
            return " ".join(text.strip() for text in texts if text.strip())
        return self.processor.tokenizer.batch_decode(out, skip_special_tokens=True)[0].strip()


def transcribe(
    audio_path: str | Path,
    model_id: str = DEFAULT_MODEL_ID,
    beam: int = 5,
    length_penalty: float = 1.05,
) -> str:
    """Convenience single-call transcription helper."""
    asr = WhisperTurboFP(model_id=model_id)
    return asr.transcribe(audio_path, beam=beam, length_penalty=length_penalty)


__all__ = ["WhisperTurboFP", "transcribe", "DEFAULT_MODEL_ID"]
