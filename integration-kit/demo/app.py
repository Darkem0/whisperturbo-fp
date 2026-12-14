from functools import lru_cache
from pathlib import Path
import subprocess

from faster_whisper import WhisperModel
import gradio as gr
from huggingface_hub import snapshot_download
import numpy as np

MODEL_ID = "darkem0/whisperturbo-fp"
REVISION = "ba8d9a7e8977ff1b7e5dfe17b36e96caa60ad8ce"
FORMAT = "formats/ct2-int8"
RATE = 16_000
MAX_SECONDS = 60
MAX_BYTES = 12 * 1024 * 1024


@lru_cache(maxsize=1)
def load_model():
    root = snapshot_download(MODEL_ID, revision=REVISION, allow_patterns=f"{FORMAT}/*")
    return WhisperModel(str(Path(root) / FORMAT), device="cpu", compute_type="int8", cpu_threads=2)


def decode_audio(path):
    try:
        result = subprocess.run(
            [
                "ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file,pipe",
                "-format_whitelist", "wav,mp3,flac,ogg,mov,matroska,webm,aac",
                "-i", path, "-map", "0:a:0", "-t", str(MAX_SECONDS + 1),
                "-ac", "1", "-ar", str(RATE), "-f", "f32le", "pipe:1",
            ],
            capture_output=True,
            check=True,
            timeout=20,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        raise gr.Error("Ses dosyası okunamadı. / Could not decode the audio file.") from exc
    audio = np.frombuffer(result.stdout, dtype="<f4")
    if not len(audio):
        raise gr.Error("Dosyada ses yok. / No audio was found.")
    if len(audio) > MAX_SECONDS * RATE:
        raise gr.Error("En fazla 60 saniye yükleyin. / Upload a clip of up to 60 seconds.")
    return audio


def transcribe(path):
    if not path:
        raise gr.Error("Bir ses dosyası seçin. / Select an audio file.")
    if Path(path).stat().st_size > MAX_BYTES:
        raise gr.Error("Dosya 12 MiB sınırını aşıyor. / The file exceeds 12 MiB.")
    audio = decode_audio(path)
    segments, _ = load_model().transcribe(audio, language="tr", beam_size=5, vad_filter=True)
    return " ".join(segment.text.strip() for segment in segments if segment.text.strip())


with gr.Blocks(title="WhisperTurbo-FP · Türkçe ses tanıma", analytics_enabled=False, delete_cache=(300, 900)) as app:
    gr.Markdown(
        "# WhisperTurbo-FP · Türkçe ses tanıma\n"
        "Tarayıcıdan en fazla 60 saniyelik bir Türkçe kayıt seçin veya mikrofondan kaydedin. "
        "Bu sayfayı yerelde çalıştırdığınızda ses kendi makinenizde işlenir. "
        "[Yerel kurulum](https://huggingface.co/darkem0/whisperturbo-fp#quick-start)\n\n"
        "Upload or record up to 60 seconds of Turkish speech. This demo runs locally using the released CTranslate2 INT8 weights."
    )
    audio = gr.Audio(sources=["upload", "microphone"], type="filepath", label="Ses kaydı / Audio")
    output = gr.Textbox(label="Transkript / Transcript", lines=5, interactive=False)
    gr.Button("Yazıya dök / Transcribe", variant="primary").click(
        transcribe, inputs=audio, outputs=output, api_name="transcribe"
    )
    sample = Path(__file__).resolve().parents[2] / "docs" / "sample_tr.wav"
    if sample.is_file():
        gr.Examples([[str(sample)]], inputs=[audio], cache_examples=False)


if __name__ == "__main__":
    app.queue(max_size=8, default_concurrency_limit=1).launch(server_name="127.0.0.1", max_file_size=MAX_BYTES)
