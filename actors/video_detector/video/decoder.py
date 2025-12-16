import subprocess
from pathlib import Path

def decode_video_to_frames(video_path: Path, output_dir: Path, fps: int = 1):
    """
    Uses ffmpeg to extract frames at fixed FPS.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        "ffmpeg",
        "-i", str(video_path),
        "-vf", f"fps={fps}",
        str(output_dir / "frame_%06d.png")
    ]

    subprocess.run(cmd, check=True)
