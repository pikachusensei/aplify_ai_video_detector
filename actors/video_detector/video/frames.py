import cv2
from pathlib import Path

def load_frames(frame_dir: Path):
    frames = []
    for frame_path in sorted(frame_dir.glob("frame_*.png")):
        img = cv2.imread(str(frame_path))
        frames.append(img)
    return frames
