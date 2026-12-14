# Türkçe Whisper · Yerel çalıştırma ve entegrasyonlar

Türkçe ses kayıtlarını yazıya dökmek, altyazı üretmek veya kendi uygulamanıza yerel STT eklemek için aynı modelden platforma uygun çıktıları hazırlayın.

| Hedef | Kullanım |
|---|---|
| Python ve CUDA | Transformers ile Safetensors |
| Masaüstü dikte ve OBS altyazı | whisper.cpp GGML |
| faster-whisper ve WhisperX | CTranslate2 |
| Apple Silicon | MLX veya WhisperKit |
| Windows, Linux ve Intel | ONNX Runtime veya OpenVINO |
| Yerel web uygulamaları ve istemciler | OpenAI uyumlu HTTP API |

[Uygulama rehberleri](docs/integrations/README.md) · [Dönüşüm tarifleri](formats/README.md) · [Yerel API kurulumu](deploy/README.md)

Dönüştürme tarifleri için bu deponun Transformers ağırlıklarını `model/` altına yerleştirin. Oluşturulan format çıktılarını bu checkpoint ile doğrulayın. ONNX, MLX, GGML ve CTranslate2 ağırlık dosyaları model sürümüne özeldir.
