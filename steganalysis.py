from PIL import Image
import numpy as np


def detect_stego(image_path):
    try:
        img = Image.open(image_path).convert("RGB")
        arr = np.array(img, dtype=np.uint8)

        flat = arr.flatten().astype(np.int16)

        if len(flat) < 100:
            return "Image too small to analyze."

        # ── Pair Analysis ──────────────────────────────────────────────
        # In a natural image, neighboring pixel values change smoothly.
        # When LSB steganography is applied, the LSB of each pixel is
        # OVERWRITTEN with hidden data bits → this breaks the natural
        # correlation between adjacent pixels.
        #
        # We compare:
        #   even_pixels  → pixels at index 0, 2, 4 ...
        #   odd_pixels   → pixels at index 1, 3, 5 ...
        #
        # Natural image  → high correlation between pairs
        # Stego image    → low correlation (LSBs are random/forced)

        even = flat[0::2]
        odd  = flat[1::2]

        min_len = min(len(even), len(odd))
        even = even[:min_len]
        odd  = odd[:min_len]

        # Correlation coefficient between adjacent pixels
        correlation = np.corrcoef(even, odd)[0, 1]

        # ── LSB Uniformity Check ───────────────────────────────────────
        # Encrypted / hidden data has very uniform 0/1 distribution.
        # Natural images have slightly uneven LSB distribution.

        lsb = flat & 1
        ones_ratio = np.sum(lsb) / len(lsb)
        uniformity = 1 - abs(ones_ratio - 0.5) * 2   # 1.0 = perfectly uniform

        # ── Decision ──────────────────────────────────────────────────
        # Stego image will have:
        #   - LOW correlation  (< 0.90)  ← pairs don't match naturally
        #   - HIGH uniformity  (> 0.92)  ← LSBs too perfectly balanced

        stego_score = 0

        if correlation < 0.90:
            stego_score += 1

        if uniformity > 0.92:
            stego_score += 1

        # Build detailed result
        result_lines = [
            f"📊 Analysis Results:",
            f"   Pixel Pair Correlation : {correlation:.4f}  (natural > 0.90)",
            f"   LSB Uniformity         : {uniformity:.4f}  (natural < 0.92)",
            f"   Stego Indicators       : {stego_score} / 2",
            "",
        ]

        if stego_score == 2:
            result_lines.append("🔴 HIGH CHANCE: Hidden data detected in this image!")
        elif stego_score == 1:
            result_lines.append("🟡 SUSPICIOUS: Image shows partial steganography signs.")
        else:
            result_lines.append("🟢 CLEAN: No strong evidence of steganography found.")

        return "\n".join(result_lines)

    except Exception as e:
        return f"Error analyzing image: {str(e)}"