from utils.paths import INPUT_DIR, FRAMES_DIR
from video.decoder import decode_video_to_frames
from video.frames import load_frames
from signals.noise import extract_noise_residual, noise_variance

def main():
    video_path = INPUT_DIR / "input.mp4"

    print("Decoding video to frames...")
    decode_video_to_frames(video_path, FRAMES_DIR, fps=1)

    print("Loading frames...")
    frames = load_frames(FRAMES_DIR)

    print(f"Total frames loaded: {len(frames)}")

    print("Extracting noise signal...")
    variances = []

    for frame in frames:
        residual = extract_noise_residual(frame)
        var = noise_variance(residual)
        variances.append(var)

    avg_variance = sum(variances) / len(variances)
    print(f"Average noise variance: {avg_variance}")

if __name__ == "__main__":
    main()
