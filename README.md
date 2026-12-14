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
  - speech-massive
  - mu-bench
  - turkspeak
  - telephony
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
          - type: wer
            value: 7.30
            name: WER (Balbal-v2)
            config: balbal-metrics-v2
          - type: cer
            value: 3.03
            name: CER (Balbal-v2)
            config: balbal-metrics-v2
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: Speech-MASSIVE (tr-TR, validation, 1,892 clips)
          type: FBK-MT/Speech-MASSIVE
          config: tr-TR
          split: validation
        metrics:
          - type: wer
            value: 7.24
            name: WER (Balbal-v2)
            config: balbal-metrics-v2
          - type: cer
            value: 2.04
            name: CER (Balbal-v2)
            config: balbal-metrics-v2
          - type: wer
            value: 10.68
            name: WER (TR-v7)
            config: tr-v7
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

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner_dark.png">
  <img src="assets/banner_light.png" alt="WhisperTurbo-FP · Turkish speech recognition · Apache-2.0" width="100%">
</picture>

# WhisperTurbo-FP · Turkish speech recognition

WhisperTurbo-FP is Emre Aslan’s Turkish fine-tune of [Whisper large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) for dictation, subtitles and batch transcription. Run it locally for **$0/min in API fees**. Local compute and electricity costs still apply.

A **3.23% word error rate** on FLEURS-TR Fixed puts FP first among the nine open models evaluated, one word error ahead of balbal-v2-manas. On multi-party calls, it made fewer errors than the other three public models in the RTT comparison. In a separate speed test, a single RTX 5070 Ti processed **18 minutes of Turkish speech in 1.9502 seconds**.

[Try the demo](https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo) · [Quick start](#quick-start) · [Benchmarks](#benchmarks) · [Confidence intervals](#how-sure-are-these-differences) · [Serving](#serving) · [Türkçe](docs/index.html)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/at_a_glance_dark.png">
  <img src="assets/at_a_glance_light.png" alt="3.23% WER on FLEURS-TR Fixed, 7.24% on Speech-MASSIVE and 7.30% on MediaSpeech. Peak 553.78× on RTX 5070 Ti. Six tests, 4,457 clips." width="100%">
</picture>

## Speed & Accuracy Landscape

![Same workstation, different workloads. FP reaches 553.78× at 12.75% mean WER. TurkMedSTT General reaches 197.65× at 12.24%.](assets/pareto-speed-accuracy.png)

The [same-machine plot](evidence/throughput-5070ti.json) pairs each model’s best shown speed with its unweighted mean WER on five tests (3,611 clips, excluding μ-Bench). FP has the highest plotted throughput. TurkMedSTT General has the lowest mean WER. Manas ran on CPU. **At matched batch 18 on 540 s**, base Turbo reached **518.71×** and FP reached **477.09×**.

On one **RTX 5070 Ti**, the peak batch processed **1,080 s in 1.9502 s** with FP16, SDPA, beam 1, a dynamic cache and batch 36. Peak VRAM was **3,212.68 MiB (3.14 GiB)**. At **553.78× real time**, that works out to **9.23 minutes of audio per wall second**, or **0.542 s** for a five-minute call and **6.50 s** for an hour. These are throughput equivalents. Individual request and streaming latency depend on buffering, queueing and decoding.

| Model | FLEURS-TR Fixed WER | Same-machine measured speed | Published reference speeds |
| --- | ---: | ---: | ---: |
| **WhisperTurbo-FP** | **3.23%** | **553.78×** · GPU · B36 · 1,080 s | — |
| Whisper large-v3-turbo | 3.28% | 518.71× · GPU · B18 | 1.6× |
| turkmedstt_general (1.55B) | 3.34% | 197.65× · GPU · B12 | — |
| Whisper large-v3 (1.55B) | — | 196.13× · GPU · B12 | 0.9× |
| balbal-v2-manas | 3.24% | 98.55× · CPU 16T · B1 | 123× |
| balbal-v2 | 4.38% | — | 236× |
| UfakZeka Kulak | — | — | 152× |
| Duyu-small | — | — | 30× |
| Seda v0.2 | 5.34% | — | 19× |
| MihuAI STT-v2 | 4.47% | — | 16× |
| Qwen3-ASR 1.7B | 5.75% | — | 0.8× CPU / ~148× A100 |
| omniASR LLM 7B | 4.48% | — | &lt;1× |
| omniASR CTC 7B | — | — | 2.4× |

**Reading the table.** Local GPU runs use the RTX 5070 Ti. B denotes batch size. All local rows use 540 s except FP’s 1,080 s peak. Both 1.55B models used about 6.0 GiB. WER comes only from the [nine-model fixed table](evidence/fleurs-tr-fixed.json). A dash means no corresponding result.

[erayyapagci/balbal-evals](https://huggingface.co/datasets/erayyapagci/balbal-evals) and the [Manas card](https://huggingface.co/erayyapagci/balbal-v2-manas) report CPU references on a Ryzen AI Max+ 395, 8 threads, batch 1, 100 clips. Some are scaled across sessions and rounded. The GPU exception is Qwen on short English audio from the [HF Open ASR Leaderboard](https://huggingface.co/spaces/hf-audio/open_asr_leaderboard) ([A100, Table 3](https://www.isca-archive.org/interspeech_2026/srivastav26_interspeech.pdf#page=3)). Compare speeds only within matching workloads and runtimes.

<details>
<summary>RTX 5070 Ti · all 540 s and 1,080 s FP16/BF16 batch profiles with the default cache</summary>

[Warm feature extraction and inference](evidence/throughput-5070ti.json) on 30-second Turkish chunks, one warmup followed by three timed runs. RTFx is seconds of audio per second of compute. PyTorch 2.14.0+cu130, CUDA 13.0, SDPA, beam 1.

| Audio | Precision | Batch | Median | RTFx | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 540 s | FP16 | 1 | 3.0246 s | 178.54× | 1,621.12 |
| 540 s | FP16 | 8 | 1.2146 s | 444.61× | 1,941.41 |
| 540 s | FP16 | 12 | 1.1696 s | 461.68× | 2,121.19 |
| 540 s | FP16 | 18 | 1.1319 s | 477.09× | 2,394.03 |
| 1,080 s | FP16 | 18 | 2.1729 s | 497.03× | 2,395.84 |
| 1,080 s | FP16 | 24 | 2.0441 s | 528.34× | 2,667.02 |
| 1,080 s | FP16 | 32 | 2.0911 s | 516.47× | 3,029.19 |
| 1,080 s | FP16 | 36 | 1.9502 s | **553.78×** | 3,212.68 |
| 1,080 s | BF16 | 18 | 2.3251 s | 464.50× | 2,395.85 |
| 1,080 s | BF16 | 36 | 2.3381 s | 461.91× | 3,212.68 |

The JSON also contains higher batches and static-cache tests. [Earlier baseline timings](evidence/open-source-timings.json) use a separate 17,199.99 s workload.

</details>

## Benchmarks

**Six tests, 4,457 held-out clips.** The [split audit](evidence/split-hygiene.json) found zero audio matches and zero text 5-gram matches. It used SHA-256 for MediaSpeech audio and file matching elsewhere. Each scored clip counts once across normalizers. TurkSpeak counts four acoustic versions of each of 67 recordings.

![Six Turkish evaluations from clean read speech to multi-party phone calls, with exact scores below](assets/benchmark-5suite.png)

| Benchmark | Clips | WER | CER | TR-v7 WER | TR-v7 CER |
| --- | ---: | ---: | ---: | ---: | ---: |
| [FLEURS-TR Fixed](evidence/fleurs-tr-fixed.json) | 743 | 3.23% | 0.89% | — | — |
| [Speech-MASSIVE](evidence/speech-massive-1892.json) | 1,892 | 7.24% | 2.04% | 10.68% | 2.36% |
| [MediaSpeech-252](evidence/mediaspeech-balbal-v2.json) | 252 | 7.30% | 3.03% | — | — |
| [TurkSpeak-67](evidence/turkspeak-robustness-268.json) | 268 | 13.15% | 5.04% | 14.08% | 5.26% |
| [RTT Holdout](evidence/rtt-holdout-456.json) | 456 | 32.85% | 22.00% | 33.31% | 22.21% |
| [μ-Bench Turkish](evidence/mubench-846.json) | 846 | 10.05% | 4.86% | 18.30% | — |

Lower word and character error rates (WER and CER) are better. The first pair uses **Balbal-v2** (`balbal-normalizer` with `metrics_v2`) except for FLEURS, which uses corrected references and allows alternate spellings. **TR-v7** uses `tr_benchmark_v7`. Compare within a row and scoring method.

### In the League of Paid APIs — at Zero API Cost

![Published API and open-model scores on FLEURS and μ-Bench. The phone panel mixes scoring methods.](assets/benchmark-api-league.png)

**μ-Bench Turkish · 846 phone-call clips.** [On the same audio](evidence/mubench-846.json), FP ranked first of five with TR-v7, a **56.38% relative WER reduction** from 41.95% to 18.30%. Manas led with Balbal-v2. Balbal’s built-in inverse text normalization (ITN) can turn a spoken email address into written symbols such as `@` and `.`, while a raw transcript may retain the spoken words.

| Model | Balbal-v2 WER | Balbal-v2 CER | TR-v7 WER |
| --- | ---: | ---: | ---: |
| WhisperTurbo-FP | 10.05% | 4.86% | 18.30% |
| balbal-v2-manas | 8.55% | 4.56% | 18.51% |
| balbal-v2 | 9.53% | 5.05% | 19.58% |
| TurkMedSTT General | 9.73% | 4.71% | 31.16% |
| Raw Turbo | 68.13% | 51.60% | 41.95% |

The [Sierra leaderboard](https://github.com/sierra-research/mu-bench/blob/main/results/leaderboard.json) and [Balbal evaluations](https://huggingface.co/datasets/erayyapagci/balbal-evals) report **12.8%** for OpenAI GPT-4o-Mini-Transcribe, **13.4%** for Deepgram Nova-3, **14.0%** for Azure Speech-v1, **14.8%** for Qwen3-ASR 1.7B (Modal), **15.7%** for Duyu-small, **15.9%** for xAI Grok-STT and **16.7%** for Whisper large-v3. FP’s **10.05%** is lower than these published figures, but the official μ-Bench scorer and Balbal-v2 normalize transcripts differently. The figures alone cannot establish which model is more accurate.

### Noise, compression and multi-party calls

![TurkSpeak under four acoustic conditions and RTT multi-party telephony. FP has lower WER than base Turbo in every column.](assets/benchmark-robustness.png)

**[TurkSpeak-67 Acoustic Stress Test](evidence/turkspeak-robustness-268.json).** Across all 268 clips, FP scored **13.15%** versus base Turbo’s **13.80%** with Balbal-v2 and **14.08%** versus **14.59%** with TR-v7. Combining 0 dB noise and 8 kbps Opus raised FP’s WER from 4.19% to 30.98%.

| Balbal-v2 WER | WhisperTurbo-FP | Base Turbo | balbal-v2-manas | TurkMedSTT General |
| --- | ---: | ---: | ---: | ---: |
| Clean | 4.19% | 4.35% | 3.04% | 3.87% |
| Opus · 8 kbps | 6.16% | 6.98% | 4.93% | 5.51% |
| Noise · 0 dB | 11.27% | 11.59% | 8.63% | 10.35% |
| 0 dB + Opus · 8 kbps | 30.98% | 32.29% | 20.05% | 25.74% |
| RTT Holdout | 32.85% | 36.62% | 34.70% | 33.97% |

**[RTT Holdout](evidence/rtt-holdout-456.json).** On 456 multi-party telephone clips, FP ranked first of four public models under both scorers. With TR-v7, FP scored **33.31%**, TurkMedSTT General 34.56%, Manas 34.78% and base Turbo 37.02%. Review names and numbers against the recording before relying on a call transcript.

### FLEURS-TR Fixed

On [743 Turkish test clips](evidence/fleurs-tr-fixed.json), FP made **427 word errors** versus **428** for Manas. The difference falls within sampling uncertainty. Manas recorded the lowest character error rate.

![FLEURS-TR Fixed WER among nine open models. FP scores 3.23% and Manas 3.24%.](assets/benchmark-fleurs-fixed.png)

<details>
<summary>All nine models, original references and wider published comparisons</summary>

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

The wider chart includes additional models and APIs outside the nine-model evidence table. The first-place claim applies only to the table above.

![Extended FLEURS-TR comparison including Whisper large-v3 and commercial services](assets/benchmark-fleurs-full-landscape.png)

</details>

### Speech-MASSIVE · voice commands

On [1,892 validated Turkish commands](evidence/speech-massive-1892.json) with no transcript reports, FP improved on base Turbo from **7.62% to 7.24%** WER with Balbal-v2 and **11.38% to 10.68%** with TR-v7. Manas reached 6.63% with Balbal-v2. Whisper decoding used FP16, SDPA, beam 5, `length_penalty=1.0` and `no_repeat_ngram_size=4`.

### MediaSpeech-252 · broadcast speech

FP recorded the lowest WER among the [fast and Turbo models compared](evidence/mediaspeech-balbal-v2.json). The larger TurkMedSTT General (1.55B, 32 decoder layers) led overall.

| Model | Balbal-v2 WER | Balbal-v2 CER |
|---|---:|---:|
| `turkmedstt/whisper-large-v3-turkish-general` | **5.73%** | **2.39%** |
| **`darkem0/whisperturbo-fp`** | 7.30% | 3.03% |
| `erayyapagci/balbal-v2-manas` | 7.78% | 3.61% |
| `erayyapagci/balbal-v2` | 9.91% | 4.16% |
| `selimc/whisper-large-v3-turbo-turkish` | 31.25% | 22.27% |

<details>
<summary>Additional normalizers for FLEURS and MediaSpeech</summary>

The [995-clip comparison](evidence/global-995.json) reports WER in Std / TR-v1 / TR-v2 order. Std lowercases and removes punctuation. These clips already count toward the six tests.

| Model | FLEURS tr_tr test (743) | MediaSpeech tr dev (252) |
|---|---:|---:|
| **WhisperTurbo-FP** | **6.77% / 5.26% / 5.00%** | 8.94% / 8.42% / 8.18% |
| Balbal v2 Manas | 7.26% / 5.43% / 5.02% | 12.48% / 9.42% / 9.25% |
| TurkMedSTT General | 9.06% / 5.44% / 5.04% | **7.23% / 6.87% / 6.67%** |
| Whisper Large-v3 Turbo (base) | 6.79% / 5.27% / — | 24.66% / 22.14% / — |

</details>

## How sure are these differences?

The [paired bootstrap](evidence/paired-bootstrap-10k.json) uses **10,000 resamples** and seed 42. Each difference is **WhisperTurbo-FP WER minus competitor WER**, in percentage points (pp). Negative favors FP. A 95% interval crossing zero leaves the ordering uncertain. The table uses the reported differences, which may differ slightly from subtracting the displayed, rounded scores.

**On RTT, FP’s advantage over Manas and base Turbo is statistically significant.** Its margin over TurkMedSTT General is uncertain. On MediaSpeech, TurkMedSTT General has a significant advantage.

> Some paired baselines differ from the main tables. Base Turbo is 3.56% on FLEURS here versus 3.28% in the nine-model comparison. On μ-Bench TR-v7 it is 74.85% versus 41.95% for raw Turbo. TurkMedSTT General scores 15.23% in that paired run and 31.16% in the main μ-Bench table, reversing its rank against FP. The TurkSpeak paired baselines match the **noise + Opus** scores in the condition report, while FP uses its overall scores. Treat those six intervals as reported only. They do not establish an overall win.

| Test · scorer | Competitor | Paired baseline WER | Δ pp [95% CI] | Result |
| --- | --- | ---: | ---: | ---: |
| FLEURS-TR Fixed | balbal-v2-manas | 3.24% | -0.01 [-0.40, 0.38] | Unclear |
| FLEURS-TR Fixed | Base Turbo | 3.56% | **-0.33 [-0.62, -0.05]** | FP wins |
| FLEURS-TR Fixed | TurkMedSTT General | 3.34% | -0.12 [-0.44, 0.21] | Unclear |
| MediaSpeech · Balbal-v2 | balbal-v2-manas | 7.78% | -0.49 [-1.15, 0.17] | Unclear |
| MediaSpeech · Balbal-v2 | Base Turbo | 16.04% | **-8.74 [-11.43, -6.25]** | FP wins |
| MediaSpeech · Balbal-v2 | TurkMedSTT General | 5.73% | 1.57 [1.01, 2.15] | Competitor wins |
| Speech-MASSIVE · Balbal-v2 | balbal-v2-manas | 6.63% | 0.60 [0.06, 1.13] | Competitor wins |
| Speech-MASSIVE · Balbal-v2 | Base Turbo | 7.62% | -0.38 [-0.82, 0.05] | Unclear |
| Speech-MASSIVE · Balbal-v2 | TurkMedSTT General | 6.79% | 0.45 [-0.01, 0.91] | Unclear |
| TurkSpeak · Balbal-v2 | balbal-v2-manas | 20.05% | -6.90 [-9.10, -4.69] | Check pairing |
| TurkSpeak · Balbal-v2 | Base Turbo | 32.29% | -19.14 [-22.20, -16.23] | Check pairing |
| TurkSpeak · Balbal-v2 | TurkMedSTT General | 25.74% | -12.59 [-15.14, -10.10] | Check pairing |
| TurkSpeak · TR-v7 | balbal-v2-manas | 21.37% | -7.28 [-9.53, -5.05] | Check pairing |
| TurkSpeak · TR-v7 | Base Turbo | 32.77% | -18.69 [-21.75, -15.77] | Check pairing |
| TurkSpeak · TR-v7 | TurkMedSTT General | 27.20% | -13.11 [-15.75, -10.59] | Check pairing |
| RTT · Balbal-v2 | balbal-v2-manas | 34.70% | **-1.84 [-3.18, -0.49]** | FP wins |
| RTT · Balbal-v2 | Base Turbo | 36.62% | **-3.76 [-5.15, -2.45]** | FP wins |
| RTT · Balbal-v2 | TurkMedSTT General | 33.97% | -1.11 [-2.36, 0.15] | Unclear |
| μ-Bench · TR-v7 | balbal-v2-manas | 18.33% | -0.03 [-1.53, 1.47] | Unclear |
| μ-Bench · TR-v7 | Base Turbo | 74.85% | **-56.55 [-59.52, -53.66]** | FP wins |
| μ-Bench · TR-v7 | TurkMedSTT General | 15.23% | 3.07 [1.99, 4.16] | Competitor wins |
| μ-Bench · Balbal-v2 | balbal-v2-manas | 8.55% | 1.50 [0.65, 2.38] | Competitor wins |
| μ-Bench · Balbal-v2 | Base Turbo | 68.13% | **-58.08 [-61.09, -55.17]** | FP wins |
| μ-Bench · Balbal-v2 | TurkMedSTT General | 9.49% | 0.56 [-0.22, 1.34] | Unclear |

## Model details

| Model details | Value |
|---|---|
| Model ID | `darkem0/whisperturbo-fp` |
| [Release](release.json) | `whisperturbo-fp-v48-mb-s0800` |
| Architecture | About 809M parameters, 32 encoder layers, 4 decoder layers, hidden size 1280 |
| Audio | 16 kHz mono, 30-second input window |
| Transcription | Turkish text with `language="tr"` and `task="transcribe"` |
| Weights | FP16 Safetensors, CTranslate2 FP16 and INT8, GGML |
| License | [Apache-2.0](LICENSE) · [NOTICE](NOTICE) · [Upstream MIT license](OPENAI-MIT-LICENSE.txt) |

FP stands for *Fast & Performance* (Fiyat–Performans).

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

## Serving

### Precision & Hardware Scaling Guide

Turbo keeps the 32-layer encoder and uses four decoder layers. Each generated token passes through fewer layers than in the 32-decoder large-v3. Batching shares GPU work across clips, while larger batches require more cache memory. Measure throughput and latency separately for your audio.

| Hardware | Runtime and precision | Evidence or starting point |
| --- | --- | --- |
| RTX 5070 Ti | Transformers · FP16 or BF16 + SDPA | Measured. At batch 36, FP16 reached 553.78× and BF16 reached 461.91×. |
| RTX 3060–5090 | Transformers FP16 or faster-whisper CT2 FP16 | Guidance. Start at batch 1 and increase until memory or latency limits bind. |
| L4 / A10G / A100 / H100 | Transformers, vLLM or faster-whisper · FP16 | Guidance. Batch concurrent requests and test queue time alongside throughput. Compare BF16 where supported. |
| Apple Silicon | MLX Whisper · FP16 | Guidance. Convert the checkpoint and verify the sample on Metal. |
| CPU | faster-whisper · CT2 INT8 (814 MB) | Sample tested. INT8 reduces weight storage and memory traffic. Measure sustained speed on your CPU. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/serving_stack_dark.png">
  <img src="assets/serving_stack_light.png" alt="Serving paths for Transformers, Docker, vLLM, CTranslate2, whisper.cpp and app integrations" width="100%">
</picture>

Obtain converted weights separately for faster-whisper or whisper.cpp and verify the [weight hashes](evidence/weight-sha256.txt).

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

Aynı kayıtları, referans metinleri ve puanlama yöntemini kullanan sonuçları karşılaştırın. WhisperTurbo-FP’nin aynı 252 MediaSpeech kaydındaki kelime hata oranı Balbal-v2 ile %7,30, TR-v1 ile %8,42 oldu.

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
