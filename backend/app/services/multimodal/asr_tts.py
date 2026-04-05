from pathlib import Path


def speech_to_text(audio_path: str) -> str:
    path = Path(audio_path)
    if not path.exists():
        return ""
    # Placeholder: connect to cloud ASR or local Whisper model.
    return f"[mock-asr] recognized from {path.name}"


def text_to_speech(text: str, output_path: str) -> str:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Placeholder: connect to cloud TTS engine and save audio bytes.
    path.write_text(f"mock_tts:{text}", encoding="utf-8")
    return str(path)
