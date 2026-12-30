# Third-party notices

Word Quest's own code and lesson content are under the MIT licence (see `LICENSE`). This repository contains **no** third-party programs,
voices or AI models. The first time it runs, the starter downloads the items below to the `tools` folder on your own
computer (the Ollama items are installed by Ollama itself), each from its official source, at the exact version
listed, and checks each file's SHA-256 checksum before using it. The machine-readable list, with every download
address and checksum, is `downloads.json`.

Each licence below was checked on 30 December 2026 against the project's own repository, package metadata or model
page. They are the licences of those projects, not of Word Quest. Some are "copyleft" licences (GPL, LGPL): Word
Quest does not copy or redistribute those programs; your computer fetches them directly from their publishers.

## Every computer (Basic mode): 686.4 MB in total

| Name | Version | Size | Official source | Licence |
|---|---|---|---|---|
| Python | 3.14.11 (Windows embeddable package, 64-bit) | 12.7 MB | [www.python.org](https://www.python.org/downloads/release/python-31411/) | PSF-2.0 |
| Kokoro voice model | v1.0 (ONNX) | 325.5 MB | [github.com](https://huggingface.co/hexgrad/Kokoro-82M) | Apache-2.0 |
| Kokoro voice styles | v1.0 | 28.2 MB | [github.com](https://huggingface.co/hexgrad/Kokoro-82M) | Apache-2.0 |
| whisper.cpp | 1.9.6 (build b5907, Windows x64, CPU) | 9.2 MB | [github.com](https://github.com/ggml-org/whisper.cpp) | MIT |
| Whisper speech model | base.en (ggml) | 148.0 MB | [huggingface.co](https://huggingface.co/ggerganov/whisper.cpp) | MIT |
| FFmpeg | 9.1 (essentials build by gyan.dev) | 119.5 MB | [github.com](https://www.gyan.dev/ffmpeg/builds/) | GPL-3.0-or-later |

The speech model is OpenAI's Whisper "base.en", converted for whisper.cpp. The voice is the Kokoro-82M model by
hexgrad, in the ONNX form published with the kokoro-onnx project; that release publishes no checksums of its own, so
the two Kokoro checksums in `downloads.json` are the ones computed from the official files on 30 December 2026.

### Python packages the voice needs (43.4 MB of the total above, from PyPI)

| Name | Version | Size | Official source | Licence |
|---|---|---|---|---|
| attrs | 26.1.0 | 0.1 MB | [files.pythonhosted.org](https://pypi.org/project/attrs/26.1.0/) | MIT |
| cffi | 2.1.1 | 0.2 MB | [files.pythonhosted.org](https://pypi.org/project/cffi/2.1.1/) | MIT-0 |
| cloudpickle | 3.1.3 | 0.0 MB | [files.pythonhosted.org](https://pypi.org/project/cloudpickle/3.1.3/) | BSD-3-Clause |
| dlinfo | 2.0.0 | 0.0 MB | [files.pythonhosted.org](https://pypi.org/project/dlinfo/2.0.0/) | MIT |
| espeakng-loader | 0.2.4 | 9.4 MB | [files.pythonhosted.org](https://pypi.org/project/espeakng-loader/0.2.4/) | MIT; bundles eSpeak NG (GPL-3.0-or-later) |
| flatbuffers | 26.12.11 | 0.0 MB | [files.pythonhosted.org](https://pypi.org/project/flatbuffers/26.12.11/) | Apache-2.0 |
| joblib | 1.6.0 | 0.3 MB | [files.pythonhosted.org](https://pypi.org/project/joblib/1.6.0/) | BSD-3-Clause |
| kokoro-onnx | 0.7.0 | 0.0 MB | [files.pythonhosted.org](https://pypi.org/project/kokoro-onnx/0.7.0/) | MIT |
| numpy | 2.6.0 | 14.3 MB | [files.pythonhosted.org](https://pypi.org/project/numpy/2.6.0/) | BSD-3-Clause; bundles OpenBLAS and other parts (BSD-3-Clause, 0BSD, MIT, CC0-1.0) |
| onnxruntime | 1.32.0 | 17.1 MB | [files.pythonhosted.org](https://pypi.org/project/onnxruntime/1.32.0/) | MIT |
| packaging | 26.4 | 0.1 MB | [files.pythonhosted.org](https://pypi.org/project/packaging/26.4/) | Apache-2.0 OR BSD-2-Clause |
| phonemizer | 3.6.0 | 0.1 MB | [files.pythonhosted.org](https://pypi.org/project/phonemizer/3.6.0/) | GPL-3.0-or-later |
| protobuf | 7.37.1 | 0.5 MB | [files.pythonhosted.org](https://pypi.org/project/protobuf/7.37.1/) | BSD-3-Clause |
| pycparser | 3.12 | 0.1 MB | [files.pythonhosted.org](https://pypi.org/project/pycparser/3.12/) | BSD-3-Clause |
| soundfile | 0.14.0 | 1.0 MB | [files.pythonhosted.org](https://pypi.org/project/soundfile/0.14.0/) | BSD-3-Clause; bundles libsndfile (LGPL-2.1-or-later) |
| typing_extensions | 4.16.0 | 0.0 MB | [files.pythonhosted.org](https://pypi.org/project/typing_extensions/4.16.0/) | PSF-2.0 |

## Only if Windows does not already have it

| Name | Version | Size | Official source | Licence |
|---|---|---|---|---|
| Microsoft Visual C++ Runtime | 14.44.35211 (2015-2022, x64) | 25.6 MB | [download.visualstudio.microsoft.com](https://learn.microsoft.com/cpp/windows/latest-supported-vc-redist) | Microsoft Software License Terms (free to install, not open source) |

Installed by Microsoft's own signed installer, which the starter downloads and opens; you accept Microsoft's terms
in that installer.

## Full mode only: 12.8 GB more

| Name | Version | Size | Official source | Licence |
|---|---|---|---|---|
| Ollama | 0.40.26 (Windows installer) | 2.1 GB | [github.com](https://ollama.com/download) | MIT |
| Qwen2.5 7B | qwen2.5:7b | 4.7 GB | [ollama.com](https://ollama.com/library/qwen2.5) | Apache-2.0 |
| Qwen2.5-VL 7B | qwen2.5vl:7b | 6.0 GB | [ollama.com](https://ollama.com/library/qwen2.5vl) | Apache-2.0 |

Ollama is installed by its own official installer. The two models are downloaded by Ollama from its own library,
which verifies them itself; the starter then compares each model's identifier with the one listed here and tells you
if Ollama's copy is a different build. If Ollama is already installed, your existing version is used.

## Included in this repository

| Name | Where | Licence |
|---|---|---|
| Microsoft Fluent Emoji (3D pictures for the shop and buddies) | `assets/3d/` | MIT, see `assets/LICENSE-fluentui-emoji.txt` |
| Lesson content, written by the project's author with AI assistance and original to this project | `curriculum/` | MIT, the same as the code (copyright linkpawan), see `curriculum/NOTICE.md` |
