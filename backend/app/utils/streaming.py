from collections.abc import Generator


def stream_text_chunks(text: str, step: int = 20) -> Generator[str, None, None]:
    for idx in range(0, len(text), step):
        yield text[idx : idx + step]
