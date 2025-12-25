import os
from CaptchaGen import CaptchaGenerator, CaptchaConfig

# -----------------------------
# Configuration dictionary
# -----------------------------
configs = {
    # Simple CAPTCHAs: no noise, no rotation
    "conf_1": CaptchaConfig(noise=False, rotate=False),

    # Rotated characters, no noise
    "conf_2": CaptchaConfig(noise=False, rotate=True),

    # Noise only
    "conf_3": CaptchaConfig(noise=True, rotate=False),

    # Noise + rotation
    "conf_4": CaptchaConfig(noise=True, rotate=True),

    # Random character colors, no rotation, no noise
    "conf_5": CaptchaConfig(noise=False, rotate=False, random_color=True),

    # Random colors + rotation
    "conf_6": CaptchaConfig(noise=False, rotate=True, random_color=True),

    # Random colors + noise
    "conf_7": CaptchaConfig(noise=True, rotate=False, random_color=True),

    # Random colors + noise + rotation
    "conf_8": CaptchaConfig(noise=True, rotate=True, random_color=True),
}

# -----------------------------
# Output folder
# -----------------------------
os.makedirs("captchas", exist_ok=True)

# -----------------------------
# Generate CAPTCHAs for each configuration
# -----------------------------
for name, cfg in configs.items():
    print(f"Generating CAPTCHAs for configuration: {name}")

    # Initialize generator with the given font folder and configuration
    gen = CaptchaGenerator("fonts", cfg)

    # Generate 1,000 CAPTCHA images per configuration
    for i in range(1_000):
        img, label = gen.generate()

        # Save image using the label as the filename
        img.save(f"captchas/{label}_{i}.png")
