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
            name: Fixed WER
          - type: cer
            value: 0.89
            name: Fixed CER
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
            name: TR-Norm WER (original references)
            config: tr-norm-original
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
            name: TR-Norm WER
            config: tr-norm
          - type: cer
            value: 3.03
            name: TR-Norm CER
            config: tr-norm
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
            name: TR-Norm WER
            config: tr-norm
          - type: cer
            value: 2.04
            name: TR-Norm CER
            config: tr-norm
          - type: wer
            value: 10.68
            name: TR-v7 WER
            config: tr-v7
      - task:
          type: automatic-speech-recognition
          name: Automatic Speech Recognition
        dataset:
          name: μ-Bench Turkish (846 clips)
          type: sierra-research/mu-bench
        metrics:
          - type: wer
            value: 18.30
            name: TR-v7 WER
            config: tr-v7
          - type: wer
            value: 9.11
            name: FP-Spoken WER (FP-TR-Spoken)
            config: fp-tr-spoken
          - type: cer
            value: 5.08
            name: FP-Spoken CER (FP-TR-Spoken)
            config: fp-tr-spoken
---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner_dark.png">
  <img src="assets/banner_light.png" alt="WhisperTurbo-FP · Turkish speech recognition · Apache-2.0" width="100%">
</picture>

# WhisperTurbo-FP · A drop-in Turkish upgrade for OpenAI Whisper Large-v3 Turbo

**When speed matters, make WhisperTurbo-FP your choice for Turkish speech recognition, from production pipelines to your home computer.**

**Hızın önemli olduğu her yerde, üretim hattınızdan evdeki bilgisayarınıza kadar Türkçe konuşma tanıma tercihiniz WhisperTurbo-FP olsun.**

WhisperTurbo-FP is Emre Aslan’s Turkish fine-tune of [OpenAI Whisper Large-v3 Turbo](https://huggingface.co/openai/whisper-large-v3-turbo). It keeps Turbo’s **809M parameters, 32 encoder layers and 4 decoder layers**. In Transformers, set both the model ID and the processor ID to `darkem0/whisperturbo-fp`. Local transcription costs **$0/min in API fees**. Compute and electricity costs still apply.

[Download v0.1.0](https://github.com/Darkem0/whisperturbo-fp/releases/tag/v0.1.0) · [Run the browser demo locally](https://github.com/Darkem0/whisperturbo-fp/tree/main/integration-kit/demo) · [Connect an app](#integrations) · [Listen to the sample and browse benchmarks](https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo) · [FP Collection](https://huggingface.co/collections/darkem0/fp-fast-and-performance-turkish-whisper-turbo-6b20307511df66977d012233)

- **54.5% lower word error rate** on [MediaSpeech](evidence/paired-bootstrap-10k.json) (16.04% → 7.30%) and **56.4% lower** on [μ-Bench TR-v7](evidence/mubench-846.json) (41.95% → 18.30%) relative to base Turbo.
- **#1 by WER** on [FLEURS-TR Fixed](evidence/fleurs-tr-fixed.json) (3.23%, nine open models) and [RTT Multi-Party](evidence/rtt-holdout-456.json) (32.85%, four public models).
- **553.78× real time** on one [RTX 5070 Ti](evidence/throughput-5070ti.json). At their best recorded batch settings, FP processed **2.8×** as much audio per second as 1.55B Whisper Large-v3, with roughly half the peak VRAM (3.14 vs 5.98 GiB).

[GPU speed](#gpu-speed) · [Benchmarks](#benchmarks) · [Prebuilt formats](#prebuilt-formats) · [Turkish ASR Leaderboard](https://huggingface.co/spaces/darkem0/turkish-asr-leaderboard) · [Türkçe](https://darkem0.github.io/whisperturbo-fp/)

![Drop-In Turkish Upgrade Over OpenAI Whisper Large-v3 Turbo](assets/benchmark-whisper-upgrade.png)

The upgrade and frontier charts use the [paired FLEURS baseline](evidence/paired-bootstrap-10k.json) of 3.56%. The [nine-model table](evidence/fleurs-tr-fixed.json) and API chart use 3.28%. FP scores 3.23% in both comparisons. The μ-Bench gain uses the main TR-v7 table.

## Quick start

Use the [Python package](https://github.com/Darkem0/whisperturbo-fp) with Python 3.10+ and Git. This [sample](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav) runs with five beams. The speed test uses one. The GitHub CLI switches to long-form transcription for recordings longer than 30 seconds.

```bash
python -m pip install git+https://github.com/Darkem0/whisperturbo-fp.git
curl -fsSL https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/sample_tr.wav -o sample_tr.wav
whisperturbo-fp sample_tr.wav --model darkem0/whisperturbo-fp
```

[Standalone Transformers script](quickstart.py) · [Audio attribution](SAMPLE_ATTRIBUTION.md)

**Expected transcript**

> Yapıları kazıyarak ya da duvar yazısı yazarak onlara saygısızlık etmeyin.

## GPU speed

![Same-machine RTX 5070 Ti frontier · WhisperTurbo-FP leads both panels, 3.23% FLEURS-TR Fixed and 32.85% RTT Multi-Party WER](assets/pareto-speed-accuracy.png)

FP sits at the top right of both panels with the highest recorded throughput and lowest WER among the plotted models. Speed and accuracy come from separate runs. The CPU point used the same workstation. The A100 reference used short English clips.

| Model | Same-machine RTX 5070 Ti GPU speed | Batch · audio | Peak VRAM | 5 min / 1 h (est.) | Other hardware |
| --- | ---: | ---: | ---: | ---: | ---: |
| **WhisperTurbo-FP** | **553.78×** | 36 · 1,080 s | **3.14 GiB** | 0.542 s / 6.50 s | — |
| Whisper large-v3-turbo | 518.71× | 18 · 540 s | 2.34 GiB | 0.578 s / 6.94 s | — |
| turkmedstt_general (1.55B) | 197.65× | 12 · 540 s | 5.98 GiB | 1.518 s / 18.21 s | — |
| Whisper large-v3 (1.55B) | 196.13× | 12 · 540 s | 5.98 GiB | 1.530 s / 18.36 s | — |
| Qwen3-ASR-1.7B | — | — | — | — | [~148× · A100](https://www.isca-archive.org/interspeech_2026/srivastav26_interspeech.pdf#page=3) |
| balbal-v2-manas | — | 1 · 540 s | — | — | 98.55× · CPU 16T |

The [peak run](evidence/throughput-5070ti.json) processed **18 minutes in 1.9502 seconds** with FP16, SDPA, beam 1 and a dynamic cache. At that sustained rate, a **5-minute call takes 0.542 s** and **1 hour takes 6.50 s**. These estimates exclude startup and queueing. Measure live latency separately.

**Matching the workload changes the comparison.** At batch 18 on 540 seconds, FP reached 477.09× and Turbo reached 518.71×. At batch 12 on 540 seconds, FP reached 461.68× and Large-v3 reached 196.13×.

<details>
<summary>CPU-only reference speeds</summary>

[Published estimates](https://huggingface.co/datasets/erayyapagci/balbal-evals) on a Ryzen AI Max+ 395, eight threads, batch 1, 100 clips. Some speeds are scaled and rounded.

balbal-v2 236× · UfakZeka Kulak 152× · Duyu-small 30× · Seda v0.2 19× · MihuAI STT-v2 16×.

</details>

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

These are project-reported results for the `whisperturbo-fp-v48-mb-s0800` release. Each table identifies its test split and scoring method. The release manifest links the results to the model by the FP16 weights’ SHA-256. [Release manifest](release.json) · [Weight hashes](evidence/weight-sha256.txt)

### μ-Bench Turkish · 846 phone clips

**#1 of five on TR-v7 at 18.30% WER.** With symmetric [FP-TR-Spoken scoring](evidence/fp_tr_normalizer.py), WhisperTurbo-FP records **9.11% WER**. The [paired test](evidence/paired-bootstrap-10k.json) shows a statistical tie with Manas at 8.94% (Δ +0.17 pp, 95% CI −0.69 to +1.03 pp) and turkmedstt_general at 9.43% (Δ −0.32 pp, 95% CI −1.10 to +0.45 pp).

| Model | TR-v7 WER | FP-Spoken WER | FP-Spoken CER |
| --- | ---: | ---: | ---: |
| **WhisperTurbo-FP** | 18.30% | 9.11% | 5.08% |
| balbal-v2-manas | 18.51% | 8.94% | 4.83% |
| balbal-v2 | 19.58% | — | — |
| turkmedstt_general | 31.16% | 9.43% | 4.98% |
| Raw Turbo | 41.95% | 70.74% | 54.51% |

**Scoring methods.** Lower word and character error rates (WER and CER) are better. TR-Norm uses `balbal-normalizer` with `metrics_v2`. FLEURS Fixed accepts alternate spellings. TR-v7 uses `tr_benchmark_v7`. FP-Spoken strips tokens such as `nokta`, `@` and `com` from both reference and prediction, so it cannot measure exact email spelling. Running the scoring code requires the separate `score_fleurs_fixed` module. A dash means no result was reported.

<details>
<summary>μ-Bench · additional TR-Norm scores</summary>

[Raw results · `balbal_metrics_v2`](evidence/mubench-846.json)

| Model | TR-Norm WER | TR-Norm CER |
| --- | ---: | ---: |
| **WhisperTurbo-FP** | 10.05% | 4.86% |
| balbal-v2-manas | 8.55% | 4.56% |
| balbal-v2 | 9.53% | 5.05% |
| turkmedstt_general | 9.73% | 4.71% |
| Raw Turbo | 68.13% | 51.60% |

</details>

### In the League of Paid APIs — at Zero API Cost

![In the League of Paid APIs — at Zero API Cost · μ-Bench Turkish, FP-TR-Spoken WER 9.11%](assets/benchmark-api-league.png)

**FP’s 9.11% is numerically lower** than the chart’s Whisper large-v3 reference (16.7%) and these [Sierra leaderboard results](https://github.com/sierra-research/mu-bench/blob/main/results/leaderboard.json) for Turkish.

ElevenLabs Scribe-v2 9.4%, GPT-4o-Mini-Transcribe 12.8%, Deepgram Nova-3 13.4%, Azure Speech 14.0%, Qwen3-ASR 1.7B (Modal) 14.8%, Grok-STT 15.9%.

**The scorers differ, so these figures cannot establish a head-to-head win.** The chart’s 24.65% Turbo reference comes from a different evaluation than [raw Turbo’s 70.74% FP-Spoken WER](evidence/mubench-846.json). For direct comparisons, read down a single column in the local μ-Bench table.

### Six evaluations · 4,457 clips

![WhisperTurbo-FP overview · six Turkish speech benchmarks and peak RTX 5070 Ti throughput](assets/benchmark-5suite.png)

![FLEURS, MediaSpeech & μ-Bench Multi-Domain WER · WhisperTurbo-FP ranks #1 on FLEURS TR-v1 and μ-Bench TR-v7](assets/benchmark-multidomain.png)

![FLEURS-TR Fixed (743 clips) — 9 Open-Model Leaderboard · WhisperTurbo-FP #1 at 3.23% WER](assets/benchmark-fleurs-fixed.png)

| Test | Clips | Scoring | WER | CER | TR-v7 WER | TR-v7 CER |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [FLEURS-TR Fixed](evidence/fleurs-tr-fixed.json) | 743 | Fixed | 3.23% | 0.89% | — | — |
| [Speech-MASSIVE](evidence/speech-massive-1892.json) | 1,892 | TR-Norm | 7.24% | 2.04% | 10.68% | 2.36% |
| [MediaSpeech](evidence/mediaspeech-balbal-v2.json) | 252 | TR-Norm | 7.30% | 3.03% | — | — |
| [μ-Bench Turkish](evidence/mubench-846.json) | 846 | FP-Spoken | 9.11% | 5.08% | 18.30% | — |
| [RTT Multi-Party](evidence/rtt-holdout-456.json) | 456 | TR-Norm | 32.85% | 22.00% | 33.31% | 22.21% |
| [TurkSpeak-67](evidence/turkspeak-robustness-268.json) | 268 | TR-Norm | 13.15% | 5.04% | 14.08% | 5.26% |

The [split audit](evidence/split-hygiene.json) found zero audio matches and zero text 5-gram matches. It checked MediaSpeech by audio SHA-256 and the other sets by file matching. Each clip counts once across scorers. The sixth evaluation, TurkSpeak, counts four versions of each of 67 recordings.

<details>
<summary>FLEURS-TR Fixed · nine open models</summary>

FP made 427 word errors, one fewer than the runner-up. The paired interval includes zero.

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

</details>

<details>
<summary>RTT calls and TurkSpeak · noise and compression</summary>

On RTT, FP also ranked first of four on TR-v7 (33.31% vs 37.02% for Turbo). On [TurkSpeak](evidence/turkspeak-robustness-268.json), adding noise and Opus compression raised FP’s WER from 4.19% to 30.98%.

| TR-Norm WER | WhisperTurbo-FP | Base Turbo | balbal-v2-manas | TurkMedSTT General |
| --- | ---: | ---: | ---: | ---: |
| Clean | 4.19% | 4.35% | 3.04% | 3.87% |
| Opus · 8 kbps | 6.16% | 6.98% | 4.93% | 5.51% |
| Noise · 0 dB | 11.27% | 11.59% | 8.63% | 10.35% |
| 0 dB + Opus · 8 kbps | 30.98% | 32.29% | 20.05% | 25.74% |
| RTT Holdout | 32.85% | 36.62% | 34.70% | 33.97% |

</details>

<details>
<summary>Speech-MASSIVE commands and MediaSpeech broadcasts</summary>

On 1,892 validated commands with no transcript reports, FP reduced TR-Norm WER from 7.62% to 7.24% and TR-v7 WER from 11.38% to 10.68% versus Turbo. Whisper decoding used FP16, SDPA, beam 5, `length_penalty=1.0` and `no_repeat_ngram_size=4`.

On the 252-clip MediaSpeech development subset, FP improved on the paired Turbo baseline of 16.04%. A larger 1.55B model recorded the lowest WER in the [five-model table](evidence/mediaspeech-balbal-v2.json).

| Model | TR-Norm WER | TR-Norm CER |
|---|---:|---:|
| `turkmedstt/whisper-large-v3-turkish-general` | **5.73%** | **2.39%** |
| **`darkem0/whisperturbo-fp`** | 7.30% | 3.03% |
| `erayyapagci/balbal-v2-manas` | 7.78% | 3.61% |
| `erayyapagci/balbal-v2` | 9.91% | 4.16% |
| `selimc/whisper-large-v3-turbo-turkish` | 31.25% | 22.27% |

</details>

<details>
<summary>FLEURS and MediaSpeech · additional normalizers</summary>

The [995-clip comparison](evidence/global-995.json) reports WER in Std / TR-v1 / TR-v2 order. Std lowercases and removes punctuation. These clips already count toward the six tests.

| Model | FLEURS tr_tr test (743) | MediaSpeech tr dev (252) |
|---|---:|---:|
| **WhisperTurbo-FP** | **6.77% / 5.26% / 5.00%** | 8.94% / 8.42% / 8.18% |
| balbal-v2-manas | 7.26% / 5.43% / 5.02% | 12.48% / 9.42% / 9.25% |
| TurkMedSTT General | 9.06% / 5.44% / 5.04% | **7.23% / 6.87% / 6.67%** |
| Whisper Large-v3 Turbo (base) | 6.79% / 5.27% / — | 24.66% / 22.14% / — |

</details>

## How sure are these differences?

The [paired bootstrap](evidence/paired-bootstrap-10k.json) used 10,000 resamples and seed 42. FP’s MediaSpeech advantage over Turbo was **8.74 percentage points** (95% CI 6.25 to 11.43). On RTT, the difference favors FP against Turbo and Manas but remains uncertain against turkmedstt_general.

<details>
<summary>All 27 paired comparisons, including μ-Bench FP-Spoken</summary>

Δ is FP minus baseline WER in percentage points. Negative favors FP. Intervals spanning zero indicate statistical ties. Differences use the reported precision. Manas abbreviates `balbal-v2-manas`. The `mubench_846_fp_tr_spoken` rows use all 846 clips.

Paired baselines can differ from the main results. FLEURS uses 3.56% for Turbo. μ-Bench TR-v7 uses 18.33%, 74.85% and 15.23% for Manas, Turbo and turkmedstt_general, respectively. Use the main table for rankings. For TurkSpeak, the six paired baselines match the noise + Opus condition while FP’s scores match the overall results. They cannot establish an overall win.

| Test | Baseline | Baseline WER | Δ pp [95% CI] | Lower WER |
| --- | ---: | ---: | ---: | ---: |
| FLEURS-TR Fixed | Manas | 3.24% | -0.01 [-0.40, +0.38] | Tie |
| FLEURS-TR Fixed | Turbo | 3.56% | -0.33 [-0.62, -0.05] | FP |
| FLEURS-TR Fixed | turkmedstt_general | 3.34% | -0.12 [-0.44, +0.21] | Tie |
| MediaSpeech · TR-Norm | Manas | 7.78% | -0.49 [-1.15, +0.17] | Tie |
| MediaSpeech · TR-Norm | Turbo | 16.04% | -8.74 [-11.43, -6.25] | FP |
| MediaSpeech · TR-Norm | turkmedstt_general | 5.73% | +1.57 [+1.01, +2.15] | Baseline |
| Speech-MASSIVE · TR-Norm | Manas | 6.63% | +0.60 [+0.06, +1.13] | Baseline |
| Speech-MASSIVE · TR-Norm | Turbo | 7.62% | -0.38 [-0.82, +0.05] | Tie |
| Speech-MASSIVE · TR-Norm | turkmedstt_general | 6.79% | +0.45 [-0.01, +0.91] | Tie |
| TurkSpeak · TR-Norm | Manas | 20.05% | -6.90 [-9.10, -4.69] | Check pairing |
| TurkSpeak · TR-Norm | Turbo | 32.29% | -19.14 [-22.20, -16.23] | Check pairing |
| TurkSpeak · TR-Norm | turkmedstt_general | 25.74% | -12.59 [-15.14, -10.10] | Check pairing |
| TurkSpeak · TR-v7 | Manas | 21.37% | -7.28 [-9.53, -5.05] | Check pairing |
| TurkSpeak · TR-v7 | Turbo | 32.77% | -18.69 [-21.75, -15.77] | Check pairing |
| TurkSpeak · TR-v7 | turkmedstt_general | 27.20% | -13.11 [-15.75, -10.59] | Check pairing |
| RTT · TR-Norm | Manas | 34.70% | -1.84 [-3.18, -0.49] | FP |
| RTT · TR-Norm | Turbo | 36.62% | -3.76 [-5.15, -2.45] | FP |
| RTT · TR-Norm | turkmedstt_general | 33.97% | -1.11 [-2.36, +0.15] | Tie |
| μ-Bench · TR-v7 | Manas | 18.33% | -0.03 [-1.53, +1.47] | Tie |
| μ-Bench · TR-v7 | Turbo | 74.85% | -56.55 [-59.52, -53.66] | FP |
| μ-Bench · TR-v7 | turkmedstt_general | 15.23% | +3.07 [+1.99, +4.16] | Baseline |
| μ-Bench · TR-Norm | Manas | 8.55% | +1.50 [+0.65, +2.38] | Baseline |
| μ-Bench · TR-Norm | Turbo | 68.13% | -58.08 [-61.09, -55.17] | FP |
| μ-Bench · TR-Norm | turkmedstt_general | 9.49% | +0.56 [-0.22, +1.34] | Tie |
| μ-Bench · FP-Spoken | Manas | 8.94% | +0.17 [-0.69, +1.03] | Tie |
| μ-Bench · FP-Spoken | turkmedstt_general | 9.43% | -0.32 [-1.10, +0.45] | Tie |
| μ-Bench · FP-Spoken | Raw Turbo | 70.74% | -61.63 [-64.80, -58.51] | FP |

</details>

## Model details

| Model details | Value |
|---|---|
| Model ID | `darkem0/whisperturbo-fp` |
| [Release](release.json) | `whisperturbo-fp-v48-mb-s0800` |
| Architecture | About 809M parameters, 32 encoder layers, 4 decoder layers, hidden size 1280 |
| Audio | 16 kHz mono, 30-second input window |
| Transcription | Turkish text with `language="tr"` and `task="transcribe"` |
| Weights | FP16 Safetensors, CTranslate2 FP16, INT8-FP16 and INT8, GGML |
| License | [Apache-2.0](LICENSE) · [NOTICE](NOTICE) · [Upstream MIT license](OPENAI-MIT-LICENSE.txt) |

FP stands for *Fast & Performance* (Fiyat–Performans).

## Serving

<details>
<summary>Hardware and precision guide</summary>

Turbo keeps the 32-layer encoder and uses four decoder layers. Each generated token passes through fewer layers than in the 32-decoder large-v3. Batching shares GPU work across clips, while larger batches require more cache memory. Measure throughput and latency separately for your audio.

| Hardware | Runtime and precision | Evidence or starting point |
| --- | --- | --- |
| RTX 5070 Ti | Transformers · FP16 or BF16 + SDPA | Measured. At batch 36, FP16 reached 553.78× and BF16 reached 461.91×. |
| RTX 3060–5090 | Transformers FP16 or faster-whisper CT2 FP16 | Guidance. Start at batch 1 and increase until memory or latency limits bind. |
| L4 / A10G / A100 / H100 | Transformers, vLLM or faster-whisper · FP16 | Guidance. Batch concurrent requests and test queue time alongside throughput. Compare BF16 where supported. |
| Apple Silicon | MLX Whisper · FP16 | Guidance. Convert the checkpoint and verify the sample on Metal. |
| CPU | faster-whisper · CT2 INT8 (814 MB) | Sample tested. INT8 reduces weight storage and memory traffic. Measure sustained speed on your CPU. |

</details>

## Prebuilt formats

| Release path | Runtime target | Weight size | Recorded test |
| --- | ---: | ---: | ---: |
| `model.safetensors` | FP16 · Transformers | 1.62 GB | [RTX 5070 Ti](evidence/throughput-5070ti.json) |
| `formats/ct2-fp16` | FP16 · faster-whisper | 1.62 GB | [CPU float32 · 10.61 s](evidence/ct2-fp16-smoke.json) |
| `formats/ct2-int8-float16` | INT8-FP16 · GPU Tensor Cores | ~814 MB | [CPU int8 · 4.556 s](evidence/ct2-int8-float16-smoke.json) |
| `formats/ct2-int8` | INT8 · CPU | 814 MB | [CPU int8 · 3.981 s](evidence/ct2-int8-smoke.json) |
| `formats/ggml/ggml-model.bin` | GGML · whisper.cpp | 1.62 GB | [CPU · 7.647 s](evidence/ggml-smoke.json) |

The [weight manifest](evidence/weight-sha256.txt) lists five paths. Both INT8 entries have the same SHA-256. Select `int8_float16` on supported NVIDIA GPUs. All four conversion checks ran on **CPU** and matched the [sample transcript](https://huggingface.co/darkem0/whisperturbo-fp/blob/main/sample_tr.txt). They measure one clip. The GPU throughput benchmark used Transformers.

### Export recipes

Prepare `model/` as shown below and install the [target dependencies](integration-kit/formats/README.md). The scripts in `integration-kit/formats/recipes/` build these additional formats locally.

| Target | Recipe | Run from the kit root |
| --- | ---: | ---: |
| ONNX | [export-onnx.sh](integration-kit/formats/recipes/export-onnx.sh) | `bash formats/recipes/export-onnx.sh` |
| WebGPU / Transformers.js | [export-webgpu.sh](integration-kit/formats/recipes/export-webgpu.sh) | `bash formats/recipes/export-webgpu.sh` |
| Apple MLX | [convert-mlx.sh](integration-kit/formats/recipes/convert-mlx.sh) | `bash formats/recipes/convert-mlx.sh model formats/mlx-fp16 /path/to/mlx-examples` |
| WhisperKit / Core ML | [convert-whisperkit.sh](integration-kit/formats/recipes/convert-whisperkit.sh) | `bash formats/recipes/convert-whisperkit.sh model formats/whisperkit` |
| OpenVINO | [export-openvino.sh](integration-kit/formats/recipes/export-openvino.sh) | `bash formats/recipes/export-openvino.sh` |

## Integrations

Choose from 19 setup examples for open-source tools and app clients. Unzip the [integration kit](https://huggingface.co/darkem0/whisperturbo-fp/resolve/main/downloads/whisperturbo-fp-one-click.zip) into a new directory and run the examples from there. The ZIP includes `demo/sample_tr.wav`, scripts and app settings. Weights are separate. Use isolated Python environments for different runtimes. The format table identifies the configurations tested for this release.

### Prepare the weights

For local timestamps, Docker and export scripts, download the Transformers checkpoint.

```bash
python -m pip install -U huggingface_hub
hf download darkem0/whisperturbo-fp --local-dir model \
  model.safetensors config.json generation_config.json preprocessor_config.json \
  tokenizer.json tokenizer_config.json special_tokens_map.json added_tokens.json \
  normalizer.json merges.txt vocab.json
```

For CT2 or GGML, use the Hub CLI to download the matching [release files](https://huggingface.co/darkem0/whisperturbo-fp/tree/main) into the kit directory. Choose one command and keep the CT2 companion files together.

```bash
hf download darkem0/whisperturbo-fp --include 'formats/ct2-fp16/*' --local-dir .
hf download darkem0/whisperturbo-fp --include 'formats/ct2-int8-float16/*' --local-dir .
hf download darkem0/whisperturbo-fp --include 'formats/ct2-int8/*' --local-dir .
hf download darkem0/whisperturbo-fp formats/ggml/ggml-model.bin --local-dir .
```

### Transcription and serving

<details>
<summary>Python / CLI</summary>

After installing the package in Quick start, use the CLI or call it from Python.

```bash
whisperturbo-fp demo/sample_tr.wav --model darkem0/whisperturbo-fp --json
```

```python
from whisperturbo_fp import WhisperTurboFP

asr = WhisperTurboFP("darkem0/whisperturbo-fp")
print(asr.transcribe("demo/sample_tr.wav"))
```

</details>

<details>
<summary>Python · local timestamps</summary>

Install FFmpeg and use the [local script](integration-kit/scripts/transcribe.py) for timestamped JSON.

```bash
python -m pip install torch transformers==4.57.6 faster-whisper==1.2.1
python scripts/transcribe.py demo/sample_tr.wav --timestamps
```

</details>

<details>
<summary>Transformers</summary>

With FFmpeg installed, load the model and processor directly from the Hub.

```bash
python -m pip install torch transformers==4.57.6
```

```python
import torch
from transformers import pipeline

asr = pipeline("automatic-speech-recognition", model="darkem0/whisperturbo-fp",
               device=0 if torch.cuda.is_available() else -1,
               dtype=torch.float16 if torch.cuda.is_available() else torch.float32)
options = {"language": "tr", "task": "transcribe", "num_beams": 5}
print(asr("demo/sample_tr.wav", generate_kwargs=options)["text"])
```

</details>

<details>
<summary>faster-whisper · FP16 / INT8-FP16 / INT8</summary>

Select a downloaded CT2 directory by setting `mode` to `fp16`, `int8-float16` or `int8`.

```bash
python -m pip install faster-whisper
```

```python
from faster_whisper import WhisperModel

mode = "int8"
device, compute = {
    "fp16": ("cuda", "float16"),
    "int8-float16": ("cuda", "int8_float16"),
    "int8": ("cpu", "int8"),
}[mode]
model = WhisperModel(f"formats/ct2-{mode}", device=device, compute_type=compute)
segments, _ = model.transcribe("demo/sample_tr.wav", language="tr")
print(" ".join(segment.text.strip() for segment in segments))
```

</details>

<details>
<summary>WhisperX · speaker diarization</summary>

Use CT2 FP16 and FFmpeg. Set `HF_TOKEN` in your environment with access to the diarization model. Alignment and diarization download separate models.

```bash
python -m pip install whisperx
python docs/integrations/whisperx-diarize.py demo/sample_tr.wav --align --diarize
```

</details>

<details>
<summary>whisper.cpp · GGML</summary>

Use a Turbo-compatible build with `whisper-cli` on your PATH.

```bash
whisper-cli -m formats/ggml/ggml-model.bin -f demo/sample_tr.wav -l tr
```

</details>

<details>
<summary>vLLM</summary>

Use a Whisper-capable vLLM installation. Send the request from another terminal.

```bash
vllm serve darkem0/whisperturbo-fp --host 127.0.0.1 --served-model-name whisperturbo-fp
```

```bash
curl -fsS http://127.0.0.1:8000/v1/audio/transcriptions \
  -F file=@demo/sample_tr.wav -F model=whisperturbo-fp -F language=tr
```

</details>

<details>
<summary>Docker · OpenAI transcription API</summary>

Free port 8000 first. The [CPU server](integration-kit/deploy/server.py) reads `model/` and accepts Turkish audio up to 50 MiB.

```bash
docker compose -f deploy/compose.yml up --build -d
curl -fsS --retry 10 --retry-connrefused --retry-delay 2 http://127.0.0.1:8000/v1/audio/transcriptions \
  -F file=@demo/sample_tr.wav -F model=whisper-large-v3-turbo-turkish -F language=tr
```

</details>

### Desktop apps and assistants

<details>
<summary>OpenWhisper · add a local CTranslate2 model</summary>

In **Settings → Models & storage → Models & engines**, choose **Add custom → Whisper model (CTranslate2)**. Enter `darkem0/whisperturbo-fp` as the Hugging Face repository and `formats/ct2-fp16` as the subfolder. For a smaller CPU download, use `formats/ct2-int8`. Add the selected model, then choose it for dictation and set the language to Turkish. The published files passed the CTranslate2 sample check. [OpenWhisper documentation](https://openwhisper.app/docs/choosing-a-model/) · [Model files](https://huggingface.co/darkem0/whisperturbo-fp/tree/main/formats)

</details>

For HTTP clients, start the Docker service above. The local server exposes the model as `whisper-large-v3-turbo-turkish`. Hugging Face downloads use `darkem0/whisperturbo-fp`.

<details>
<summary>OpenWhispr</summary>

In versions supporting custom OpenAI transcription endpoints, enter these values.

```text
Base URL = http://127.0.0.1:8000/v1
Model = whisper-large-v3-turbo-turkish
Language = tr
API key = local
```

</details>

<details>
<summary>Handy</summary>

If custom model import is available, select the local GGML file and assign a dictation shortcut.

```text
Engine = Whisper
Model = formats/ggml/ggml-model.bin
Language = Turkish
```

</details>

<details>
<summary>Obsidian Voice Notes</summary>

Set `VAULT` to your vault path. This installs a new copy of the [plugin](integration-kit/obsidian-whisperturbo-fp/main.js) with the Docker model ID. Enable it in Community plugins and click the microphone twice to start and stop.

```bash
VAULT="/path/to/vault"
plugin=obsidian-whisperturbo-fp
dest="$VAULT/.obsidian/plugins/$plugin"
mkdir -p "$VAULT/.obsidian/plugins" && mkdir "$dest" &&
cp "$plugin/manifest.json" "$dest/" &&
sed 's|darkem0/whisperturbo-fp|whisper-large-v3-turbo-turkish|g' "$plugin/main.js" > "$dest/main.js"
```

</details>

<details>
<summary>Claude / Cursor / OpenCode · MCP</summary>

Install in a virtual environment. Merge the matching JSON into your client configuration. Replace the absolute paths, restrict `WHISPER_AUDIO_DIR` to your audio folder and call `transcribe_turkish` with a relative path.

```bash
python -m pip install -r docs/integrations/requirements-mcp.txt
```

**Claude / Cursor**

```json
{
  "mcpServers": {
    "whisper-tr-turbo": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": ["/absolute/path/to/docs/integrations/mcp-stt-server.py"],
      "env": {
        "WHISPER_AUDIO_DIR": "/absolute/path/to/allowed/audio",
        "WHISPER_API_BASE": "http://127.0.0.1:8000/v1"
      }
    }
  }
}
```

**OpenCode**

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "whisper-tr-turbo": {
      "type": "local",
      "command": ["/absolute/path/to/venv/bin/python", "/absolute/path/to/docs/integrations/mcp-stt-server.py"],
      "environment": {
        "WHISPER_AUDIO_DIR": "/absolute/path/to/allowed/audio",
        "WHISPER_API_BASE": "http://127.0.0.1:8000/v1"
      },
      "enabled": true
    }
  }
}
```

</details>

<details>
<summary>OBS Studio · LocalVocal</summary>

Add the LocalVocal filter to the microphone and route the output to a text source.

```text
External model file = formats/ggml/ggml-model.bin
Language = Turkish
Task = Transcribe
```

</details>

<details>
<summary>Home Assistant · Wyoming</summary>

Use CT2 FP16. In Home Assistant on the same host network, add Wyoming Protocol at `127.0.0.1:10300` and choose Turkish STT in Assist.

```bash
docker compose -f docs/integrations/home-assistant-wyoming.yml up -d
```

</details>

### Voice pipelines and API clients

<details>
<summary>LiveKit</summary>

Use inside a LiveKit worker after startup. The [adapter](integration-kit/docs/integrations/livekit-agent-tr.py) sends one turn at a time.

```bash
python -m pip install 'livekit-agents[openai,silero]'
```

```python
from livekit.plugins import openai


def build_turkish_stt(base_url: str = "http://127.0.0.1:8000/v1") -> openai.STT:
    return openai.STT(
        base_url=base_url,
        api_key="local",
        language="tr",
        model="whisper-large-v3-turbo-turkish",
    )

from livekit.agents import AgentSession
from livekit.plugins import silero

session = AgentSession(stt=build_turkish_stt(), vad=silero.VAD.load())
```

</details>

<details>
<summary>Pipecat</summary>

Insert `stt` after the voice activity detector in your pipeline. The [adapter](integration-kit/docs/integrations/pipecat-whisper-tr.py) sends one turn at a time.

```bash
python -m pip install 'pipecat-ai[openai]'
```

```python
from pipecat.services.openai.stt import OpenAISTTService
from pipecat.transcriptions.language import Language


def build_turkish_stt(base_url: str = "http://127.0.0.1:8000/v1") -> OpenAISTTService:
    return OpenAISTTService(
        base_url=base_url,
        api_key="local",
        settings=OpenAISTTService.Settings(model="whisper-large-v3-turbo-turkish", language=Language.TR),
    )

stt = build_turkish_stt()
```

</details>

<details>
<summary>Open WebUI</summary>

Use this environment on the same Compose network as `whisper-tr`. Check saved Audio settings in the admin panel.

```dotenv
AUDIO_STT_ENGINE=openai
AUDIO_STT_OPENAI_API_BASE_URL=http://whisper-tr:8000/v1
AUDIO_STT_OPENAI_API_KEY=local
AUDIO_STT_OPENAI_API_REQUEST_FORMAT=multipart
AUDIO_STT_MODEL=whisper-large-v3-turbo-turkish
```

</details>

<details>
<summary>Node.js · OpenAI SDK</summary>

Save as `transcribe.mjs` and run `node transcribe.mjs`. The [bundled example](integration-kit/docs/integrations/nodejs-openai-sdk.mjs) uses native fetch.

```bash
npm install openai
```

```js
import OpenAI from "openai";
import { createReadStream } from "node:fs";

const client = new OpenAI({ baseURL: "http://127.0.0.1:8000/v1", apiKey: "local" });
const result = await client.audio.transcriptions.create({
  file: createReadStream("demo/sample_tr.wav"),
  model: "whisper-large-v3-turbo-turkish", language: "tr"
});
console.log(result.text);
```

</details>

<details>
<summary>C# · OpenAI SDK</summary>

Replace `SttClient/Program.cs` with the code below, then run `dotnet run --project SttClient` from the kit root. The [bundled example](integration-kit/docs/integrations/Program.cs) uses HttpClient.

```bash
dotnet new console -o SttClient
dotnet add SttClient package OpenAI
```

```csharp
using System.ClientModel;
using OpenAI;
using OpenAI.Audio;

var client = new OpenAIClient(new ApiKeyCredential("local"),
    new OpenAIClientOptions { Endpoint = new Uri("http://127.0.0.1:8000/v1") });
var audio = client.GetAudioClient("whisper-large-v3-turbo-turkish");
AudioTranscription result = audio.TranscribeAudio("demo/sample_tr.wav",
    new AudioTranscriptionOptions { Language = "tr" });
Console.WriteLine(result.Text);
```

</details>

## Training Data & Split Hygiene

WhisperTurbo-FP builds on `openai/whisper-large-v3-turbo` (809M parameters, 32 encoder layers and 4 decoder layers).

Selected sources used in fine-tuning include the Turkish subset of [ESPnet YODAS (OWSM v4)](https://huggingface.co/datasets/espnet/yodas_owsmv4) and the training split of the [ISSAI Turkish Speech Corpus](https://huggingface.co/datasets/issai/Turkish_Speech_Corpus). Fine-tuning also used separate training or validation splits from some corpora represented in the evaluations.

The [split audit](evidence/split-hygiene.json) reports zero audio-file matches and zero text 5-gram matches for the held-out splits it checked.

## Limitations

The evaluations cover Turkish. Check accuracy on your own audio, especially for names, numbers and noisy recordings. Use voice activity detection to filter silence and review important transcripts. For live applications, measure end-to-end latency with your own chunking and buffering settings.

## Türkçe sık sorulan sorular

**WhisperTurbo-FP’nin OpenAI Whisper Large-v3 Turbo ve Large-v3’ten farkı nedir?**

WhisperTurbo-FP, Turbo ile aynı 809 milyon parametreli mimariyi kullanır (32 kodlayıcı, 4 kod çözücü katmanı). Transformers’ta Türkçe için model ve işlemci kimliğini değiştirmeniz yeterli. Turbo’ya göre kelime hata oranı MediaSpeech’te **%54,5** (%16,04 → %7,30), μ-Bench TR-v7’de **%56,4** (%41,95 → %18,30) düştü.

RTX 5070 Ti’da FP’nin tepe hızı **553,78×** oldu. Tepe hızları karşılaştırıldığında FP, 1,55 milyar parametreli Large-v3’ten **2,8 kat** daha hızlı çalıştı ve yaklaşık yarısı kadar ekran kartı belleği kullandı (3,14 GiB ve 5,98 GiB). Grup boyutları farklıydı.

**Kendi kaydımı nasıl yazıya dökerim?**

Kısa, 16 kHz tek kanallı bir WAV dosyası için hızlı başlangıçtaki `sample_tr.wav` yolunu değiştirin. Uzun kayıtlar için yerel zaman damgaları örneğini kullanın. Özellikle gürültülü görüşmelerde isimleri ve sayıları ses kaydıyla karşılaştırın.

**Eğitim verisi hangi kaynaklardan geldi ve test sızıntısı nasıl kontrol edildi?**

İnce ayarda kullanılan kaynaklar arasında [ESPnet YODAS (OWSM v4)](https://huggingface.co/datasets/espnet/yodas_owsmv4) Türkçe alt kümesi ve [ISSAI Turkish Speech Corpus](https://huggingface.co/datasets/issai/Turkish_Speech_Corpus) eğitim bölümü yer alıyor. Değerlendirmelerde adı geçen bazı veri setlerinin, puanlamada kullanılan bölümlerden ayrı eğitim veya doğrulama bölümleri de ince ayarda kullanıldı. [Veri ayrımı denetimi](evidence/split-hygiene.json), kontrol edilen değerlendirme bölümlerinde ses dosyası eşleşmesi ve metinde beş sözcüklük dizi eşleşmesi bulmadığını raporluyor.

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
