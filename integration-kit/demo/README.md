# WhisperTurbo-FP · Local browser demo

Record or upload up to 60 seconds of Turkish audio. The interface listens on 127.0.0.1 and transcribes on CPU using the published CTranslate2 INT8 weights. The first run downloads about 814 MB of weights.

From the repository root, with Python 3.10+ and FFmpeg available:

```bash
python -m pip install -r integration-kit/demo/requirements.txt
python integration-kit/demo/app.py
```

Open the local URL printed by Gradio. Use the included Turkish sample to check transcription. The browser can also record from the microphone when permission is granted.
