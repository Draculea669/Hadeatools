import subprocess
from pathlib import Path


def convert_gsm_to_mp3(input_file: str, output_file: str | None = None) -> str:
    source = Path(input_file)
    if not source.exists():
        raise FileNotFoundError(f"Input file not found: {source}")

    if output_file is None:
        output_file = str(source.with_suffix(".mp3"))

    command = ["ffmpeg", "-y", "-i", str(source), output_file]
    subprocess.run(command, check=True)
    return output_file
