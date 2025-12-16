import cv2
import numpy as np

def extract_noise_residual(image):
    """
    Extract noise residual by subtracting a blurred version
    from the original image.
    """

    # Convert to grayscale (noise is intensity-based)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply Gaussian blur (removes structure)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Noise residual = original - blurred
    residual = gray.astype(np.float32) - blurred.astype(np.float32)

    return residual


def noise_variance(residual):
    """
    Compute variance of noise residual.
    """
    return float(np.var(residual))
