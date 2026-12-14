# WhisperTurbo-FP Launch & Visibility Playbook

## 1. Live Links
- **Hugging Face Model:** https://huggingface.co/darkem0/whisperturbo-fp
- **FP Collection:** https://huggingface.co/collections/darkem0/fp-fast-and-performance-turkish-whisper-turbo-6b20307511df66977d012233
- **Live Showcase Space:** https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo
- **Author (Emre Aslan):** https://www.linkedin.com/in/emre-aslan-626584223/

---

## 2. Leaderboard Submissions

### A. Turkish ASR Benchmark (`RsGoksel/turkish-asr-benchmark-public` / `turkmedstt`)
Run the official evaluation script on `darkem0/whisperturbo-fp` (local GPU or Google Colab T4):
```bash
pip install faster-whisper jiwer num2words soundfile librosa huggingface_hub
wget https://huggingface.co/datasets/RsGoksel/turkish-asr-benchmark-public/resolve/main/eval/tsb_eval.py
wget https://huggingface.co/datasets/RsGoksel/turkish-asr-benchmark-public/resolve/main/eval/trnorm.py
python tsb_eval.py darkem0/whisperturbo-fp
```
Then open a **New Discussion** on [`RsGoksel/turkish-asr-benchmark-public`](https://huggingface.co/datasets/RsGoksel/turkish-asr-benchmark-public/discussions) and attach `tsb_out/results.json` and `tsb_out/rows.csv`.

### B. `erayyapagci/fleurs-tr-fixed`
Open a Discussion / PR on [`erayyapagci/fleurs-tr-fixed`](https://huggingface.co/datasets/erayyapagci/fleurs-tr-fixed/discussions) sharing our `score_fleurs_fixed.py` verification (`darkem0/whisperturbo-fp`: **4.06% orig / 3.23% fixed / 0.89% CER**, 427 word errors on 743 clips).

### C. Hugging Face Open ASR Leaderboard (`hf-audio/open_asr_leaderboard`)
Submit `darkem0/whisperturbo-fp` via the leaderboard request form on Hugging Face (`pipeline_tag: automatic-speech-recognition`, `language: tr`, `license: apache-2.0`).

---

## 3. PyPI & GitHub Release Commands

### Push to GitHub (`Darkem0/whisperturbo-fp`)
```bash
gh auth login
cd /home/e/Documents/Codex/2026-12-13/en-x20/work/whisperturbo-fp-github
gh repo create Darkem0/whisperturbo-fp --public --description "WhisperTurbo-FP: Fast & Performance Turkish Whisper Large-v3 Turbo (Apache-2.0)"
git push -u origin main
```
Enable GitHub Pages from `Settings -> Pages -> Branch: main /docs` to publish `docs/index.html` live.

### Publish `pip install whisperturbo-fp` to PyPI
```bash
cd /home/e/Documents/Codex/2026-12-13/en-x20/work/whisperturbo-fp
python -m build
twine upload dist/*
```

---

## 4. Hugging Face Model Tree & Discoverability Strategy
- **Model Tree:** Optionally publish lightweight sibling repos (e.g. `darkem0/whisperturbo-fp-CT2-INT8` and `darkem0/whisperturbo-fp-GGML`) with `base_model: darkem0/whisperturbo-fp` and `base_model_relation: quantized` in YAML frontmatter so Hugging Face displays a populated Model Tree and captures format-specific searches.
- **Community PRs (Polite, Benchmark-Backed):**
  - Open a PR on `awesome-turkish-nlp` / Turkish AI repositories listing `darkem0/whisperturbo-fp` (Apache-2.0, 3.23% FLEURS-TR Fixed, 493.1× RTFx on RTX 5070 Ti).
  - Share the ready-to-use `integration-kit/obsidian-whisperturbo-fp/` plugin and `whisperturbo-fp-one-click.zip` with Turkish Obsidian / OpenWhispr / Handy users.

---

## 5. Announcement Drafts

### LinkedIn (Türkçe)
> Açık kaynaklı Türkçe ses tanıma modeli **WhisperTurbo-FP** (`darkem0/whisperturbo-fp`) Apache-2.0 lisansıyla yayında!
>
> - **Doğruluk:** `erayyapagci/fleurs-tr-fixed` üzerinde **%3.23 WER** (`balbal-v2-manas` %3.24, ham `whisper-large-v3-turbo` %3.28), MediaSpeech-252'de **%8.42 TR-Norm WER**, μ-Bench'te ham Turbo'ya kıyasla **%56.38** daha az hata (`TR-v7`).
> - **Hız:** RTX 5070 Ti üzerinde **493.1× gerçek zamanlı** (540 saniyelik ses 1.095 saniyede, yalnızca **2.07 GiB VRAM**).
> - **Her Platforma Hazır:** `transformers` FP16, `faster-whisper` (`ct2-fp16` ve 814 MB `ct2-int8`), `whisper.cpp` (`ggml`), tek tıkla Docker API ve Obsidian Türkçe Sesli Not eklentisi.
>
> Model: https://huggingface.co/darkem0/whisperturbo-fp
> Vitrin & Benchmarklar: https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo
> FP Koleksiyonu: https://huggingface.co/collections/darkem0/fp-fast-and-performance-turkish-whisper-turbo-6b20307511df66977d012233

### Reddit `r/LocalLLaMA` / `Show HN` (English)
> **WhisperTurbo-FP (Apache-2.0): Fast & Performance Turkish Whisper Large-v3 Turbo — 3.23% FLEURS-TR Fixed WER, 493× real-time on RTX 5070 Ti (< 2.1 GiB VRAM)**
>
> Released `darkem0/whisperturbo-fp` with pre-verified weights in `transformers` FP16, CTranslate2 (`fp16` & `int8`), and `ggml` (`whisper.cpp`), plus a 1-click Docker OpenAI-compatible server and Obsidian voice-note plugin.
> - Strict zero test-set overlap verified (`evidence/split-hygiene.json`).
> - Lowest WER among 9 compared open-weight Turkish models on `erayyapagci/fleurs-tr-fixed` (3.23% vs `balbal-v2-manas` 3.24%, base Turbo 3.28%, `turkmedstt_general` 3.34%).
> - Model: https://huggingface.co/darkem0/whisperturbo-fp | Showcase: https://huggingface.co/spaces/darkem0/whisperturbo-fp-demo

---

## 6. Exact Pinned Revision for `RsGoksel/turkspeak-bench-store`
When ready to submit to `RsGoksel/turkspeak-bench-store`, paste these 4 lines (with your preferred `training_data:` disclosure):
```
submit: darkem0/whisperturbo-fp
revision: 42897323e7fadbd0b5f14b9eb9481a8bc719e1ff
backend: faster-whisper-ct2
training_data: <your disclosure>
```
