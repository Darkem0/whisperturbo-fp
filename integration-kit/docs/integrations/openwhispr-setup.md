# OpenWhispr

1. [Yerel API'yi](../../deploy/README.md) başlatın.
2. OpenWhispr’de özel OpenAI uyumlu transkripsiyon sağlayıcısı seçeneği varsa Base URL alanına `http://127.0.0.1:8000/v1`, model alanına `whisper-large-v3-turbo-turkish`, dil alanına Türkçe girin. Boş anahtar kabul edilmiyorsa yerel kurulumda `local` kullanın.
3. Özel endpoint seçeneği olmayan sürümlerde yerel Whisper model kitaplığını uygulamanın desteklediği modeller için kullanın. WhisperTurbo-FP ile dikte için [Handy](handy-setup.md) veya [yerel API istemcisi](nodejs-openai-sdk.mjs) kullanılabilir.

[OpenWhispr yerel Whisper kılavuzu](https://github.com/OpenWhispr/openwhispr/blob/main/LOCAL_WHISPER_SETUP.md)
