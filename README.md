---
language:
  - tr
pipeline_tag: automatic-speech-recognition
library_name: transformers
base_model: openai/whisper-large-v3-turbo
base_model_relation: finetune
license: apache-2.0
tags:
  - whisper
  - whisper-large-v3-turbo
  - whisperturbo-fp
  - turkish
  - turkce
  - turkish-asr
  - turkish-stt
  - speech-to-text
  - speech-recognition
  - audio
  - asr
  - fast-and-performance
  - fiyat-performans
  - local-inference
  - faster-whisper
  - ctranslate2
  - whisper.cpp
  - ggml
metrics:
  - wer
  - cer
widget:
  - src: https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav
    example_title: Türkçe konuşma örneği
model-index:
  - name: WhisperTurbo-FP
    results:
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          type: erayyapagci/fleurs-tr-fixed
          name: FLEURS-TR Fixed (743 clips)
        metrics:
          - type: wer
            name: WER (%, fixed references, balbal-normalizer)
            value: 3.23
          - type: cer
            name: CER (%, fixed references, balbal-normalizer)
            value: 0.89
          - type: wer
            name: WER (%, original references, balbal-normalizer)
            value: 4.06
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          type: google/fleurs
          name: FLEURS Turkish (743 clips)
          config: tr_tr
          split: test
        metrics:
          - type: wer
            name: WER (%, Std)
            value: 6.77
          - type: wer
            name: WER (%, TR-v1)
            value: 5.26
          - type: wer
            name: WER (%, TR-v2)
            value: 5.00
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          type: ymoslem/MediaSpeech
          name: MediaSpeech Turkish (local dev subset, 252 clips)
        metrics:
          - type: wer
            name: WER (%, Std)
            value: 8.94
          - type: wer
            name: WER (%, TR-v1)
            value: 8.42
          - type: wer
            name: WER (%, TR-v2)
            value: 8.18
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          type: sierra-research/mu-bench
          name: μ-Bench (tr-TR, 846 clips)
        metrics:
          - type: wer
            name: WER (%, Balbal metrics_v2)
            value: 10.05
          - type: cer
            name: CER (%, Balbal metrics_v2)
            value: 4.86
          - type: wer
            name: WER (%, tr_benchmark_v7)
            value: 18.30
---

# WhisperTurbo-FP · Turkish Whisper Large-v3 Turbo

**Fast & Performance (Fiyat–Performans)** · Turkish speech-to-text · Türkçe konuşmayı metne dönüştürme

[**Live Showcase Space**](https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo) · [**FP Collection**](https://huggingface.co/collections/darkem0/fp-fast-and-performance-turkish-whisper-turbo-6b20307511df66977d012233) · [Sample audio](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav) · [Apache-2.0](LICENSE)

`darkem0/whisperturbo-fp` is a Turkish ASR fine-tune of [OpenAI Whisper Large-v3 Turbo](https://huggingface.co/openai/whisper-large-v3-turbo) for local dictation, subtitles and batch transcription. It retains the base model’s 32 encoder layers and 4 decoder layers (809M parameters, `d_model=1280`).

| Result | Measurement |
|---|---|
| **3.23% WER** · [FLEURS-TR Fixed](evidence/fleurs-tr-fixed.json) | 427 word errors across 743 clips, the lowest word error rate among the nine models compared |
| **8.42% WER** · [MediaSpeech](evidence/global-995.json) | Turkish dev subset, 252 clips, TR-v1 normalization |
| **493.13× real time** · [RTX 5070 Ti](evidence/throughput-5070ti.json) | Warm batch throughput, FP16 + SDPA, batch 12, beam 1, 2.07 GiB peak VRAM |

## Quickstart

Install the dependencies for the Transformers example. The code downloads the [prerecorded sample](SAMPLE_ATTRIBUTION.md) and runs on CPU or CUDA.

```bash
python -m pip install torch transformers soundfile huggingface_hub
```

```python
import soundfile as sf
import torch
from huggingface_hub import hf_hub_download
from transformers import pipeline

model_id = "darkem0/whisperturbo-fp"
sample = hf_hub_download(model_id, "sample_tr.wav")
audio, rate = sf.read(sample, dtype="float32")
asr = pipeline("automatic-speech-recognition", model=model_id,
               device=0 if torch.cuda.is_available() else -1)
result = asr({"array": audio, "sampling_rate": rate},
             generate_kwargs={"language": "tr", "task": "transcribe"})
print(result["text"])
```

[Reference transcript](sample_tr.txt) · 16 kHz mono

> Yapıları kazıyarak ya da duvar yazısı yazarak onlara saygısızlık etmeyin.

For the `whisperturbo-fp` CLI, save [sample_tr.wav](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav) in the working directory first.

```bash
python -m pip install whisperturbo-fp
whisperturbo-fp sample_tr.wav --model darkem0/whisperturbo-fp
```

## Model formats

| Format | Runtime | Weight size | Release check |
|---|---|---:|---|
| [Safetensors FP16](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/model.safetensors) | Transformers | 1.62 GB | [SHA-256](release.json) |
| CTranslate2 FP16 | faster-whisper | 1.62 GB | [CPU, float32 compute · 10.61 s](evidence/ct2-fp16-smoke.json) |
| CTranslate2 INT8 | faster-whisper | 814 MB | [CPU, int8 compute · 3.981 s](evidence/ct2-int8-smoke.json) |
| GGML | whisper.cpp | 1.62 GB | [CPU · 7.647 s](evidence/ggml-smoke.json) |

Sizes are rounded in decimal units. The three converted formats matched the sample transcript exactly in individual CPU smoke tests. These timings cover one example. Check the [Hub files](https://huggingface.co/darkem0/whisperturbo-fp/tree/main) against the [weight filenames and SHA-256 checksums](evidence/weight-sha256.txt) to identify each build.

For CPU inference, CTranslate2 INT8 has the smallest weight file. The following example requires `faster-whisper`, a local `formats/ct2-int8/` directory and `sample_tr.wav`.

```python
from faster_whisper import WhisperModel

model = WhisperModel("formats/ct2-int8", device="cpu", compute_type="int8")
segments, _ = model.transcribe("sample_tr.wav", language="tr", vad_filter=True)
print(" ".join(segment.text.strip() for segment in segments))
```

The [integration ZIP](downloads/whisperturbo-fp-one-click.zip) includes [local API setup](integration-kit/deploy/README.md), an [Obsidian voice notes plugin](integration-kit/obsidian-whisperturbo-fp/README.md) and sample audio. Download the weights separately. See the [conversion recipes](integration-kit/formats/README.md) for MLX, WhisperKit, ONNX and OpenVINO, plus the [WebGPU export script](integration-kit/formats/recipes/export-webgpu.sh).

## Evaluation

Lower word error rate (WER) and character error rate (CER) are better. Compare scores **within a column** because reference corrections and text normalization affect the results. A dash marks an unreported score.

### FLEURS-TR Fixed · 743 clips

[`score_fleurs_fixed.py` results](evidence/fleurs-tr-fixed.json) use `balbal-normalizer` and alternate spellings. The original and fixed columns score the same clips against different references. Six comparison rows come from the benchmark’s `results.md`, as marked in the JSON.

| Model | Original WER | Fixed WER | Fixed CER |
|---|---:|---:|---:|
| **darkem0/whisperturbo-fp** | **4.06%** | **3.23%** | 0.89% |
| erayyapagci/balbal-v2-manas | 4.10% | 3.24% | **0.87%** |
| openai/whisper-large-v3-turbo | 4.07% | 3.28% | 0.90% |
| turkmedstt/whisper-large-v3-turkish-general | 4.17% | 3.34% | 1.10% |
| erayyapagci/balbal-v2 | 5.22% | 4.38% | 1.17% |
| mihuai/turkish-stt-66m-v2 | 5.26% | 4.47% | 1.28% |
| facebook/omniASR-LLM-7B | 5.31% | 4.48% | 1.18% |
| atasoglu/seda-v0.2 | 6.20% | 5.34% | 1.60% |
| Qwen/Qwen3-ASR-1.7B | 6.52% | 5.75% | 1.47% |

WhisperTurbo-FP recorded **one fewer word error** than Balbal v2 Manas (427 vs. 428). Manas had the lower CER (0.87% vs. 0.89%).

### FLEURS and MediaSpeech · 995 clips

The [995-clip evaluation](evidence/global-995.json) uses the FLEURS `tr_tr` test set (743 clips) and a local MediaSpeech `tr` dev subset (252 clips). Each cell gives WER in **Std / TR-v1 / TR-v2** order. Std lowercases text and strips punctuation.

| Model | FLEURS WER | MediaSpeech WER |
|---|---:|---:|
| **WhisperTurbo-FP** | **6.77% / 5.26% / 5.00%** | 8.94% / 8.42% / 8.18% |
| Balbal v2 Manas | 7.26% / 5.43% / 5.02% | 12.48% / 9.42% / 9.25% |
| TurkMedSTT General | 9.06% / 5.44% / 5.04% | **7.23% / 6.87% / 6.67%** |
| Whisper Large-v3 Turbo (base) | 6.79% / 5.27% / — | 24.66% / 22.14% / — |

### μ-Bench Turkish · 846 clips

[Both scoring methods](evidence/mubench-846.json) use the same `tr-TR` clips. Balbal v2 Manas has the lowest WER with `metrics_v2`. WhisperTurbo-FP has the lowest WER with `tr_benchmark_v7`, down from 41.95% for the base model to 18.30% (56.38% relative reduction).

| Model | Balbal metrics_v2 WER | Balbal metrics_v2 CER | TR-v7 WER |
|---|---:|---:|---:|
| **WhisperTurbo-FP** | 10.05% | 4.86% | **18.30%** |
| Balbal v2 Manas | **8.55%** | **4.56%** | 18.51% |
| Balbal v2 | 9.53% | 5.05% | 19.58% |
| TurkMedSTT General | 9.73% | 4.71% | 31.16% |
| Whisper Large-v3 Turbo (base) | — | — | 41.95% |

The [split audit](evidence/split-hygiene.json) found zero audio matches and zero text 5-gram matches on the splits it checked. It used SHA-256 for MediaSpeech audio and file matching for the other entries.

## GPU throughput

On an NVIDIA GeForce RTX 5070 Ti, the [warm benchmark](evidence/throughput-5070ti.json) timed feature extraction and GPU inference on 540 seconds of Turkish speech (18 × 30 seconds). Each elapsed time is the median of three runs with FP16, SDPA and beam size 1 (PyTorch `2.14.0+cu130`, CUDA 13.0).

| Batch size | Median elapsed | Throughput | Peak VRAM |
|---:|---:|---:|---:|
| 12 | 1.0950 s | 493.13× real time | 2,121.19 MiB (2.07 GiB) |
| 8 | 1.1909 s | 453.45× real time | 1,942.11 MiB (1.90 GiB) |

Throughput measures audio seconds processed per second of wall time. Streaming latency requires a separate measurement. The [other model timings](evidence/open-source-timings.json) cover 17,199.99 seconds of audio under a different protocol, so they cannot establish a direct speed ranking.

## Use and limitations

Use Turkish audio and check accuracy on your own recording conditions. For long recordings, segment the audio and consider voice activity detection to reduce spurious text during silence or music. Review transcripts before relying on them for consequential decisions.

**Türkçe özet** · WhisperTurbo-FP, Türkçe dikte, altyazı ve toplu ses çözümleme için uyarlanmış bir Whisper Large-v3 Turbo modelidir. FLEURS-TR Fixed karşılaştırmasındaki dokuz model arasında en düşük kelime hata oranını elde etti (%3,23). MediaSpeech’te TR-v1 ile en düşük hata oranı TurkMedSTT General’a aittir (%6,87).

[Release manifest](release.json) · [Apache-2.0 license](LICENSE) · [NOTICE](NOTICE) · [Upstream MIT license](OPENAI-MIT-LICENSE.txt) · [Sample attribution (CC BY 4.0)](SAMPLE_ATTRIBUTION.md) · [Turkish ASR Collection](https://huggingface.co/collections/darkem0/turkish-speech-recognition-asr-6b1f150d02cea42b069a276c)

## Citation

```bibtex
@misc{aslan2026whisperturbofp,
  author       = {Emre Aslan},
  title        = {WhisperTurbo-FP: Fast & Performance Turkish Speech Recognition},
  year         = {2026},
  howpublished = {\url{https://huggingface.co/darkem0/whisperturbo-fp}}
}
```

[Emre Aslan · LinkedIn](https://www.linkedin.com/in/emre-aslan-626584223/)
