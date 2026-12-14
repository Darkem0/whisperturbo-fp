# Dönüşüm reçeteleri ve cihazlar

Ana kaynak `model/` altındaki bu deponun yerel Whisper checkpoint’idir. Beklenen mimari **32 encoder / 4 decoder**.  

## Windows ve Linux: ONNX Runtime

PyTorch CPU, Transformers 4.57.6, FFmpeg ve `optimum-onnx[onnxruntime]` kurulu bir Python ortamında, paket kökünden:

```bash
bash formats/recipes/export-onnx.sh formats/onnx-fp32
python formats/recipes/validate.py onnx formats/onnx-fp32
```

ONNX export Linux/WSL’de CPU ve opset 18 kullanır. Grafiklerle birlikte dış tensör dosyaları, tokenizer, processor ve generation config taşınır. Bu dönüşümü veri veya eğitim süreçleriyle aynı anda çalıştırmayın. Mevcut makinede bellek sınırı olan bir işlem kullanın. [Optimum ONNX export](https://huggingface.co/docs/optimum-onnx/onnx/usage_guides/export_a_model)

## Intel: OpenVINO

PyTorch CPU, FFmpeg ve `optimum-intel[openvino]` bulunan ayrı ortamda:

```bash
bash formats/recipes/export-openvino.sh formats/openvino-fp16
python formats/recipes/validate.py openvino formats/openvino-fp16
```

XML ve BIN dosyalarını aynı klasörde tutun. Komutun smokes testi CPU kullanır. Intel GPU/NPU için seçtiğiniz OpenVINO sürümünün cihaz ve sürücü matrisine bakın. [OpenVINO export](https://huggingface.co/docs/optimum-intel/openvino/export)

## Apple Silicon: MLX / Metal

```bash
brew install ffmpeg
python3 -m venv .venv-mlx
source .venv-mlx/bin/activate
pip install mlx-whisper
python formats/recipes/verify-metal.py formats/mlx-fp16 demo/sample_tr.wav
```

MLX dosyaları sizde yoksa upstream `mlx-examples` deposunu klonlayın. Dönüştürücünün bağımlılıklarıyla `bash formats/recipes/convert-mlx.sh model formats/mlx-fp16 /path/to/mlx-examples` çalıştırın. [MLX Whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper)

## macOS ve iOS: Core ML / WhisperKit

Modeli Apple Silicon ve Xcode bulunan bir Mac’te dönüştürün. WhisperKit Tools deposunun kurulumunu izleyin ve aynı terminalde:

```bash
xcrun --find coremlcompiler
bash formats/recipes/convert-whisperkit.sh model formats/whisperkit
```

Oluşan ve decoder ile ses encoder’ını içeren alt klasörü WhisperKit CLI’a yerel model olarak verin. Argmax deposunun kökünden:

```bash
swift run argmax-cli transcribe --model-path /absolute/path/to/converted-bundle \
  --audio-path /absolute/path/to/demo/sample_tr.wav --language tr
```

iOS uygulaması için aynı klasörü uygulamanın varlık indirme akışına veya uygulama kaynaklarına ekleyin. [WhisperKit Tools](https://github.com/argmaxinc/whisperkittools) · [Argmax Swift SDK](https://github.com/argmaxinc/argmax-oss-swift)
