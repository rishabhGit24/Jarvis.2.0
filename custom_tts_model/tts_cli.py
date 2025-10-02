import argparse
import os
import sys
from TTS.api import TTS as CoquiTTS


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--text', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--language', default='en')
    parser.add_argument('--speaker_wav', nargs='+', required=True)
    parser.add_argument('--model', default='tts_models/multilingual/multi-dataset/xtts_v2')
    args = parser.parse_args()

    os.makedirs(os.path.dirname(args.out), exist_ok=True)

    tts = CoquiTTS(model_name=args.model)
    tts.tts_to_file(
        text=args.text,
        speaker_wav=args.speaker_wav,
        language=args.language,
        file_path=args.out,
    )


if __name__ == '__main__':
    sys.exit(main())


