from utils.paths import INPUT_DIR, FRAMES_DIR
from video.decoder import decode_video_to_frames
from video.frames import load_frames
from signals.noise import extract_noise_residual, noise_variance, noise_correlation


def main():
    video_path = INPUT_DIR / "input.mp4"

    print("Decoding video to frames...")
    decode_video_to_frames(video_path, FRAMES_DIR, fps=1)

    print("Loading frames...")
    frames = load_frames(FRAMES_DIR)

    print(f"Total frames loaded: {len(frames)}")

    print("Extracting noise signals...")

    residuals = []
    variances = []
    
    for frame in frames:
        residual = extract_noise_residual(frame)
        residuals.append(residual)
        variances.append(noise_variance(residual))
    
    avg_variance = sum(variances) / len(variances)
    
    correlations = []
    for i in range(len(residuals) - 1):
        corr = noise_correlation(residuals[i], residuals[i + 1])
        correlations.append(corr)
    
    avg_correlation = sum(correlations) / len(correlations)
    
    print(f"Average noise variance: {avg_variance}")
    print(f"Average temporal noise correlation: {avg_correlation}")
    

if __name__ == "__main__":
    main()
