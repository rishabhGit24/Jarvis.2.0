Clone TTS External Venv Setup (Python 3.10/3.11)

1) Create a venv in custom_tts_model:
   python3.11 -m venv venv_clone

2) Activate it and install Coqui TTS and deps:
   source venv_clone/bin/activate
   pip install --upgrade pip wheel setuptools
   pip install TTS==0.15.6 torch==2.2.2 pydub

3) Export CUSTOM_TTS_PYTHON to point to that Python:
   export CUSTOM_TTS_PYTHON="$(pwd)/venv_clone/bin/python"

Jarvis will auto-use this interpreter for voice cloning when in-process TTS is unavailable.


