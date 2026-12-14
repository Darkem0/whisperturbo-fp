#!/usr/bin/env python3
"""Minimal quickstart for darkem0/whisperturbo-fp."""
import sys
import soundfile as sf
import torch
from transformers import WhisperForConditionalGeneration, WhisperProcessor

MODEL_ID = "darkem0/whisperturbo-fp"
AUDIO = sys.argv[1] if len(sys.argv) > 1 else "sample_tr.wav"

processor = WhisperProcessor.from_pretrained(MODEL_ID)
device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float16 if device == "cuda" else torch.float32
model = WhisperForConditionalGeneration.from_pretrained(MODEL_ID, torch_dtype=dtype).to(device).eval()

wave, sr = sf.read(AUDIO, dtype="float32")
if wave.ndim > 1:
    wave = wave.mean(axis=1)
inputs = processor.feature_extractor([wave], sampling_rate=16000, return_tensors="pt", return_attention_mask=True)
with torch.inference_mode():
    ids = model.generate(
        input_features=inputs.input_features.to(device, dtype=dtype),
        attention_mask=inputs.attention_mask.to(device),
        language="tr",
        task="transcribe",
        num_beams=5,
        length_penalty=1.05,
    )
print(processor.tokenizer.batch_decode(ids, skip_special_tokens=True)[0].strip())
