const { Plugin, Notice } = require("obsidian");

const DEFAULT_ENDPOINT = "http://localhost:8000/v1/audio/transcriptions";

module.exports = class WhisperTurboFPPlugin extends Plugin {
  async onload() {
    this.mediaRecorder = null;
    this.chunks = [];

    this.addRibbonIcon("microphone", "WhisperTurbo-FP: Sesli Not Kaydet / Durdur", async () => {
      if (this.mediaRecorder && this.mediaRecorder.state === "recording") {
        this.mediaRecorder.stop();
        new Notice("WhisperTurbo-FP: Transkripsiyon yapılıyor...");
      } else {
        await this.startRecording();
      }
    });

    this.addCommand({
      id: "whisperturbo-fp-toggle-recording",
      name: "Türkçe Sesli Not Kaydını Başlat / Durdur",
      callback: async () => {
        if (this.mediaRecorder && this.mediaRecorder.state === "recording") {
          this.mediaRecorder.stop();
        } else {
          await this.startRecording();
        }
      },
    });
  }

  async startRecording() {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      this.chunks = [];
      this.mediaRecorder = new MediaRecorder(stream);
      this.mediaRecorder.ondataavailable = (e) => {
        if (e.data.size > 0) this.chunks.push(e.data);
      };
      this.mediaRecorder.onstop = async () => {
        stream.getTracks().forEach((t) => t.stop());
        const blob = new Blob(this.chunks, { type: "audio/webm" });
        await this.transcribeAndInsert(blob);
      };
      this.mediaRecorder.start();
      new Notice("WhisperTurbo-FP: Kayıt başladı (durdurmak için tekrar tıklayın)");
    } catch (err) {
      new Notice("Mikrofon erişimi başarısız: " + err.message);
    }
  }

  async transcribeAndInsert(blob) {
    const form = new FormData();
    form.append("file", blob, "note.webm");
    form.append("model", "darkem0/whisperturbo-fp");
    form.append("language", "tr");

    try {
      const res = await fetch(DEFAULT_ENDPOINT, { method: "POST", body: form });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      const text = (data.text || "").trim();
      const view = this.app.workspace.activeEditor?.editor;
      if (view && text) {
        view.replaceSelection(text + " ");
        new Notice("WhisperTurbo-FP: Not eklendi.");
      } else {
        new Notice("Aktif editör bulunamadı veya metin boş.");
      }
    } catch (err) {
      new Notice("Yerel WhisperTurbo-FP sunucusuna bağlanılamadı: " + err.message);
    }
  }
};
