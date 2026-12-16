# CAPTCHA Generator

A configurable Python CAPTCHA image generator built with Pillow.

## Features

- Random text using digits, lowercase, uppercase, letters, alphanumeric, or a custom character set.
- Multiple TrueType fonts loaded from a font directory.
- Optional per-character rotation (up to ±25 degrees).
- Optional dot and line noise.
- Optional random character colors.
- Configurable image dimensions and text length.

## Requirements

- Python 3.9 or newer.
- Pillow 10.0.0 or newer.

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Project layout

```text
Captcha-Generator/
├── CaptchaGen/
│   ├── __init__.py
│   └── CaptchaGen.py
├── examples/
│   └── sample.py
├── fonts/
├── images/
│   └── sample.jpg
├── pyproject.toml
├── requirements.txt
└── readme.md
```

The importable package is `CaptchaGen`. The example script is located at `examples/sample.py`.

## Usage

Run the included example from the repository root:

```bash
python examples/sample.py
```

The example generates 1,000 images for each of eight configurations and writes them to a `captchas/` directory. It loads font files from the repository's `fonts/` directory.

You can also use the generator directly:

```python
from CaptchaGen import CaptchaConfig, CaptchaGenerator

config = CaptchaConfig(
    width=200,
    height=80,
    min_len=4,
    max_len=6,
    text_mode="alnum",
    rotate=True,
    noise=True,
    random_color=False,
)

generator = CaptchaGenerator("fonts", config)
image, text = generator.generate()
image.save(f"captcha-{text}.png")
```

The `generate()` method returns a Pillow image and the corresponding CAPTCHA text.

## Configuration

| Option | Default | Description |
|---|---:|---|
| `width`, `height` | 200, 80 | Output image dimensions in pixels |
| `min_len`, `max_len` | 4, 6 | Inclusive range for generated text length |
| `rotate` | `False` | Rotate individual characters randomly |
| `noise` | `False` | Add dot and line noise |
| `random_color` | `False` | Use random character colors |
| `dot_count` | 200 | Number of dots when noise is enabled |
| `line_count` | 8 | Number of lines when noise is enabled |
| `text_mode` | `"alnum"` | Character set: `digits`, `lower`, `upper`, `letters`, `alnum`, or `custom` |
| `custom_charset` | `None` | Character set used when `text_mode="custom"` |

At least one `.ttf` font must be available in the directory passed to `CaptchaGenerator`. A missing font raises `RuntimeError`; an invalid text mode or missing custom character set raises `ValueError`.

## Limitations

This project generates CAPTCHA images; it does not provide server-side verification, rate limiting, session management, or an accessibility alternative. Those responsibilities must be implemented by the application that uses the generated images.

## License

This project is distributed under the GNU General Public License v3.0 or later. See [LICENSE](LICENSE).
