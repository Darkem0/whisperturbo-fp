---
language:
  - tr
pipeline_tag: automatic-speech-recognition
library_name: transformers
base_model: openai/whisper-large-v3-turbo
base_model_relation: finetune
license: apache-2.0
tags:
  - whisperturbo-fp
  - whisper-large-v3-turbo
  - turkish
  - turkce
  - turkish-asr
  - turkish-stt
  - speech-to-text
  - speech-recognition
  - asr
  - whisper
  - audio
  - fast-and-performance
  - fiyat-performans
  - faster-whisper
  - ctranslate2
  - whisper.cpp
  - ggml
  - local-inference
  - fleurs
  - mediaspeech
  - mu-bench
metrics:
  - wer
  - cer
widget:
  - src: https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav
    example_title: Türkçe örnek
model-index:
  - name: WhisperTurbo-FP
    results:
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: FLEURS-TR Fixed (tr_tr, test, 743 clips)
          type: erayyapagci/fleurs-tr-fixed
          split: test
        metrics:
          - type: wer
            value: 3.23
            name: WER (fixed references, balbal-normalizer)
          - type: cer
            value: 0.89
            name: CER (fixed references, balbal-normalizer)
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: FLEURS (tr_tr, test, 743 clips)
          type: google/fleurs
          config: tr_tr
          split: test
        metrics:
          - type: wer
            value: 4.06
            name: WER (original references, balbal-normalizer)
            config: balbal-original
          - type: wer
            value: 6.77
            name: WER (Std)
            config: std
          - type: wer
            value: 5.26
            name: WER (TR-v1)
            config: tr-v1
          - type: wer
            value: 5.00
            name: WER (TR-v2)
            config: tr-v2
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: MediaSpeech (tr, local dev subset, 252 clips)
          type: ymoslem/MediaSpeech
        metrics:
          - type: wer
            value: 8.94
            name: WER (Std)
            config: std
          - type: wer
            value: 8.42
            name: WER (TR-v1)
            config: tr-v1
          - type: wer
            value: 8.18
            name: WER (TR-v2)
            config: tr-v2
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: μ-Bench Turkish (846 clips)
          type: sierra-research/mu-bench
        metrics:
          - type: wer
            value: 10.05
            name: WER (Balbal metrics_v2)
            config: balbal-metrics-v2
          - type: cer
            value: 4.86
            name: CER (Balbal metrics_v2)
            config: balbal-metrics-v2
          - type: wer
            value: 18.30
            name: WER (TR-v7)
            config: tr-v7
---

<p align="center">
<img class="dark:hidden" src="assets/banner_light.png" alt="WhisperTurbo-FP, an Apache-2.0 Turkish speech recognition model based on Whisper Large-v3 Turbo" width="100%">
<img class="hidden dark:block" src="assets/banner_dark.png" alt="WhisperTurbo-FP, an Apache-2.0 Turkish speech recognition model based on Whisper Large-v3 Turbo" width="100%">
</p>

<p align="center">
<a href="https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo"><img class="dark:hidden" src="https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-xl-dark.svg" alt="Open WhisperTurbo-FP Showcase in Hugging Face Spaces"><img class="hidden dark:block" src="https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-xl.svg" alt="Open WhisperTurbo-FP Showcase in Hugging Face Spaces"></a>
</p>

# WhisperTurbo-FP · Turkish speech recognition

[WhisperTurbo-FP](https://huggingface.co/darkem0/whisperturbo-fp) is Emre Aslan’s Turkish speech-to-text fine-tune of [Whisper Large-v3 Turbo](https://huggingface.co/openai/whisper-large-v3-turbo). Use it for Turkish dictation, subtitles and batch transcription. FP stands for *Fast & Performance* (Fiyat–Performans).

The model scored **3.23% word error rate (WER)** on FLEURS-TR Fixed and **8.42% WER** on the MediaSpeech Turkish dev subset with TR-v1. In a separate batch test, it processed **540 seconds of speech in 1.0950 seconds** on an RTX 5070 Ti.

| Model details | Value |
|---|---|
| Model ID | `darkem0/whisperturbo-fp` |
| [Release](release.json) | `whisperturbo-fp-v48-mb-s0800` |
| Architecture | About 809M parameters, 32 encoder layers, 4 decoder layers, hidden size 1280 |
| Audio | 16 kHz mono, 30-second input window |
| Transcription | Turkish text with `language="tr"` and `task="transcribe"` |
| Weights | FP16 Safetensors, CTranslate2 FP16 and INT8, GGML |
| License | [Apache-2.0](LICENSE) · [NOTICE](NOTICE) · [Upstream MIT license](OPENAI-MIT-LICENSE.txt) |

<p align="center">
<img class="dark:hidden" src="assets/at_a_glance_light.png" alt="3.23% WER on FLEURS-TR Fixed, 8.42% on MediaSpeech (TR-v1), 493.1× batch throughput on RTX 5070 Ti and four weight formats" width="100%">
<img class="hidden dark:block" src="assets/at_a_glance_dark.png" alt="3.23% WER on FLEURS-TR Fixed, 8.42% on MediaSpeech (TR-v1), 493.1× batch throughput on RTX 5070 Ti and four weight formats" width="100%">
</p>

[Quick start](#quick-start) · [Benchmarks](#benchmarks) · [Serving](#serving) · [Integrations](#integrations) · [Limitations](#limitations) · [Citation](#citation)

## Quick start

Save [sample_tr.wav](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav) in your working directory. Compare your output with the [sample transcript](sample_tr.txt). See [sample attribution](SAMPLE_ATTRIBUTION.md) for the audio source and license.

### Command line and Python

```bash
python -m pip install git+https://github.com/Darkem0/whisperturbo-fp.git
whisperturbo-fp sample_tr.wav --model darkem0/whisperturbo-fp
```

```python
from whisperturbo_fp import WhisperTurboFP

asr = WhisperTurboFP("darkem0/whisperturbo-fp")
print(asr.transcribe("sample_tr.wav"))
```

### Transformers

For the 16 kHz mono sample, use [quickstart.py](quickstart.py) or the equivalent code below. The example uses beam search with five beams. The throughput measurement uses one.

```bash
python -m pip install torch transformers soundfile
```

```python
import soundfile as sf
import torch
from transformers import WhisperForConditionalGeneration, WhisperProcessor

model_id = "darkem0/whisperturbo-fp"
device = "cuda" if torch.cuda.is_available() else "cpu"
dtype = torch.float16 if device == "cuda" else torch.float32
processor = WhisperProcessor.from_pretrained(model_id)
model = WhisperForConditionalGeneration.from_pretrained(model_id, torch_dtype=dtype).to(device).eval()

audio, sr = sf.read("sample_tr.wav", dtype="float32")
inputs = processor.feature_extractor([audio], sampling_rate=sr, return_tensors="pt", return_attention_mask=True)
with torch.inference_mode():
    ids = model.generate(
        input_features=inputs.input_features.to(device, dtype=dtype),
        attention_mask=inputs.attention_mask.to(device),
        language="tr", task="transcribe", num_beams=5, length_penalty=1.05,
    )
print(processor.tokenizer.batch_decode(ids, skip_special_tokens=True)[0].strip())
```

## Benchmarks

Lower word and character error rates (WER and CER) are better. Compare scores within a column. Changing the reference text or normalizer can change the ranking.

### FLEURS-TR Fixed

On the [743 Turkish test clips](evidence/fleurs-tr-fixed.json), `score_fleurs_fixed.py` uses `balbal-normalizer` and accepts alternate spellings. WhisperTurbo-FP had the **lowest fixed WER among the nine models below**, with 427 word errors against 428 for Balbal v2 Manas. Manas had the lowest fixed CER.

![Fixed-reference WER on 743 FLEURS clips, led by WhisperTurbo-FP at 3.23% and Balbal v2 Manas at 3.24%](assets/benchmark-fleurs-fixed.png)

| Model | Original WER | Fixed WER | Fixed CER |
|---|---:|---:|---:|
| **`darkem0/whisperturbo-fp`** | **4.06%** | **3.23%** | 0.89% |
| `erayyapagci/balbal-v2-manas` | 4.10% | 3.24% | **0.87%** |
| `openai/whisper-large-v3-turbo` (base) | 4.07% | 3.28% | 0.90% |
| `turkmedstt/whisper-large-v3-turkish-general` | 4.17% | 3.34% | 1.10% |
| `erayyapagci/balbal-v2` | 5.22% | 4.38% | 1.17% |
| `mihuai/turkish-stt-66m-v2` | 5.26% | 4.47% | 1.28% |
| `facebook/omniASR-LLM-7B` | 5.31% | 4.48% | 1.18% |
| `atasoglu/seda-v0.2` | 6.20% | 5.34% | 1.60% |
| `Qwen/Qwen3-ASR-1.7B` | 6.52% | 5.75% | 1.47% |

### FLEURS and MediaSpeech

The [995-clip evaluation](evidence/global-995.json) reports WER in **Std / TR-v1 / TR-v2** order. Std lowercases text and strips punctuation. A dash marks an unreported score. On the MediaSpeech dev subset, TR-v1 WER fell from 22.14% for the base model to 8.42% for WhisperTurbo-FP, a **61.97% relative reduction**. TurkMedSTT General scored lowest on that subset.

| Model | FLEURS tr_tr test (743) | MediaSpeech tr dev (252) |
|---|---:|---:|
| **WhisperTurbo-FP** | **6.77% / 5.26% / 5.00%** | 8.94% / 8.42% / 8.18% |
| Balbal v2 Manas | 7.26% / 5.43% / 5.02% | 12.48% / 9.42% / 9.25% |
| TurkMedSTT General | 9.06% / 5.44% / 5.04% | **7.23% / 6.87% / 6.67%** |
| Whisper Large-v3 Turbo (base) | 6.79% / 5.27% / — | 24.66% / 22.14% / — |

### μ-Bench Turkish

The [two scoring methods](evidence/mubench-846.json) use the same 846 clips. WhisperTurbo-FP scored lowest with `tr_benchmark_v7` (TR-v7), a **56.38% relative WER reduction** from the base model. Balbal v2 Manas scored lowest with Balbal `metrics_v2`.

| Model | Balbal WER | Balbal CER | TR-v7 WER |
|---|---:|---:|---:|
| **WhisperTurbo-FP** | 10.05% | 4.86% | **18.30%** |
| Balbal v2 Manas | **8.55%** | **4.56%** | 18.51% |
| Balbal v2 | 9.53% | 5.05% | 19.58% |
| TurkMedSTT General | 9.73% | 4.71% | 31.16% |
| Whisper Large-v3 Turbo (base) | — | — | 41.95% |

![Four models compared on FLEURS and MediaSpeech using TR-v1 WER and on μ-Bench using TR-v7 WER](assets/benchmark-multidomain.png)

The [split audit](evidence/split-hygiene.json) found zero audio matches and zero text 5-gram matches on the checked splits. Audio checks used SHA-256 for MediaSpeech and file matching elsewhere.

### Batch throughput

The [RTX 5070 Ti benchmark](evidence/throughput-5070ti.json) measured warm feature extraction and GPU inference on 540 seconds of Turkish audio (18 × 30 seconds). Each row reports the median of three runs with FP16, SDPA and beam size 1 (PyTorch 2.14.0+cu130, CUDA 13.0).

| Batch size | Median elapsed | Throughput (RTFx) | Peak VRAM |
|---:|---:|---:|---:|
| 12 | 1.0950 s | **493.13×** | 2,121.19 MiB (2.07 GiB) |
| 8 | 1.1909 s | 453.45× | 1,942.11 MiB (1.90 GiB) |

RTFx measures seconds of audio processed per second. Streaming latency requires a separate test. The [other models’ timings](evidence/open-source-timings.json) use a different workload of 17,199.99 seconds.

<details>
<summary>Supplementary charts with comparisons outside the release evidence</summary>

The wider FLEURS chart includes Whisper Large-v3 and commercial APIs absent from the nine-model results. The speed chart mixes workloads and includes unverified points, including the base model’s throughput. Use the tables above for reported scores and avoid ranking runtimes from these charts.

![Expanded FLEURS comparison including additional models and commercial APIs outside the verified table](assets/benchmark-fleurs-full-landscape.png)

![Illustrative speed and accuracy plot combining separate workloads and unverified baseline scores](assets/pareto-speed-accuracy.png)

</details>

## Serving

Use [Transformers](#transformers) for Python inference or the Docker example for a local HTTP endpoint. For faster-whisper and whisper.cpp, obtain the matching converted files separately and check the [weight hashes](evidence/weight-sha256.txt).

<p align="center">
<img class="dark:hidden" src="assets/serving_stack_light.png" alt="WhisperTurbo-FP serving options with Transformers, Docker, vLLM, faster-whisper, whisper.cpp and app integrations" width="100%">
<img class="hidden dark:block" src="assets/serving_stack_dark.png" alt="WhisperTurbo-FP serving options with Transformers, Docker, vLLM, faster-whisper, whisper.cpp and app integrations" width="100%">
</p>

| Runtime | Weights | Evidence or setup |
|---|---|---|
| Transformers | FP16 Safetensors (1.62 GB) | [RTX 5070 Ti batch test](evidence/throughput-5070ti.json) |
| Docker / FastAPI | Safetensors | [Local CPU server](integration-kit/deploy/server.py) |
| vLLM | Safetensors | Example command below, unbenchmarked here |
| faster-whisper | CTranslate2 FP16 (1.62 GB) | [CPU, float32 compute, 10.61 s](evidence/ct2-fp16-smoke.json) |
| faster-whisper | CTranslate2 INT8 (814 MB) | [CPU, int8 compute, 3.981 s](evidence/ct2-int8-smoke.json) |
| whisper.cpp | GGML (1.62 GB) | [CPU, 7.647 s](evidence/ggml-smoke.json) |

All three conversions matched the [sample transcript](sample_tr.txt) in single-clip CPU checks. These timings describe that sample only. File sizes use decimal units.

<details>
<summary><b>Docker and FastAPI (server.py)</b></summary>

Extract the [integration ZIP](downloads/whisperturbo-fp-one-click.zip). From the extracted directory, use the Hugging Face CLI to place the Transformers checkpoint and processor files in `model/`, then start the [CPU service](integration-kit/deploy/compose.yml).

```bash
hf download --local-dir model darkem0/whisperturbo-fp \
  model.safetensors config.json generation_config.json preprocessor_config.json \
  tokenizer.json tokenizer_config.json special_tokens_map.json added_tokens.json \
  normalizer.json merges.txt vocab.json
docker compose -f deploy/compose.yml up --build
```

Send a request from a second terminal in the extracted directory. The server accepts the local model ID `whisper-large-v3-turbo-turkish`.

```bash
curl -fsS http://127.0.0.1:8000/v1/audio/transcriptions -F file=@demo/sample_tr.wav -F model=whisper-large-v3-turbo-turkish -F language=tr
```

```python
from openai import OpenAI

client = OpenAI(base_url="http://127.0.0.1:8000/v1", api_key="unused")
with open("demo/sample_tr.wav", "rb") as f:
    out = client.audio.transcriptions.create(model="whisper-large-v3-turbo-turkish", file=f, language="tr")
print(out.text)
```

</details>

<details>
<summary><b>vLLM transcription API</b></summary>

Use a vLLM installation with Whisper transcription support. Stop the Docker service first if it is using port 8000.

```bash
vllm serve darkem0/whisperturbo-fp --served-model-name whisperturbo-fp
```

```bash
curl http://localhost:8000/v1/audio/transcriptions \
  -F file=@sample_tr.wav \
  -F model=whisperturbo-fp \
  -F language=tr
```

</details>

<details>
<summary><b><code>faster-whisper</code> with CTranslate2</b></summary>

```python
from faster_whisper import WhisperModel

# Point to the local CT2 directory containing model.bin and its companion files.
model = WhisperModel("formats/ct2-int8", device="cpu", compute_type="int8")
segments, _ = model.transcribe("sample_tr.wav", language="tr", vad_filter=True)
print(" ".join(s.text.strip() for s in segments))
```

</details>

<details>
<summary><b><code>whisper.cpp</code> with GGML</b></summary>

```bash
# With the GGML file in formats/ggml/
whisper-cli -m formats/ggml/ggml-model.bin -f sample_tr.wav -l tr
```

</details>

---

## Integrations

- The [Obsidian voice notes plugin](integration-kit/obsidian-whisperturbo-fp/main.js) sends the Hub ID by default. To use the Docker server, change the plugin’s `model` form value in `main.js` to `whisper-large-v3-turbo-turkish` before loading it.
- [App examples](integration-kit/docs/integrations/README.md) cover OpenWhispr, Handy, OBS, MCP clients, LiveKit, Pipecat and WhisperX.
- [Export recipes](integration-kit/formats/README.md) cover MLX, WhisperKit, ONNX and OpenVINO. The [WebGPU export script](integration-kit/formats/recipes/export-webgpu.sh) is also included.
- [SHA256SUMS](SHA256SUMS) lists the original checkpoint and supporting files. The [weight manifest](evidence/weight-sha256.txt) also covers the three conversions.

[Showcase Space](https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo) · [FP Collection](https://huggingface.co/collections/darkem0/fp-fast-and-performance-turkish-whisper-turbo-6b20307511df66977d012233) · [Turkish ASR Collection](https://huggingface.co/collections/darkem0/turkish-speech-recognition-asr-6b1f150d02cea42b069a276c)

## Limitations

The evaluations cover Turkish. Check accuracy on your own audio, especially for names, numbers and noisy recordings. Use voice activity detection to filter silence and review important transcripts. For live applications, measure end-to-end latency with your own chunking and buffering settings.

## Türkçe sık sorulan sorular

**Türkçe konuşmayı nasıl yazıya dönüştürebilirim?**

[Hızlı başlangıç](#quick-start) örneğinde `sample_tr.wav` yerine kendi ses dosyanızı kullanın. Transformers örneği 16 kHz tek kanallı kısa kayıtlar içindir.

**Hangi sonuçları karşılaştırabilirim?**

Aynı kayıtları ve puanlama yöntemini kullanan sonuçları karşılaştırın. Temel modele göre kelime hata oranı MediaSpeech’te (TR-v1) %22,14’ten %8,42’ye, μ-Bench’te (TR-v7) %41,95’ten %18,30’a düştü.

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
