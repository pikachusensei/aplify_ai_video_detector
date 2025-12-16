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

def noise_correlation(residual1, residual2):
    """
    Compute correlation between two noise residuals.
    """

    r1 = residual1.flatten()
    r2 = residual2.flatten()

    # Avoid division by zero
    if r1.std() == 0 or r2.std() == 0:
        return 0.0

    corr = np.corrcoef(r1, r2)[0, 1]
    return float(corr)

