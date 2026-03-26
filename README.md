# Image Compressor

A simple Python CLI tool to compress images (JPEG, PNG, WebP) while preserving quality.

## Installation

```bash
git clone https://github.com/Al-Muaalemi/image-compressor.git
cd image-compressor
pip install -r requirements.txt
```

## Usage

Compress a single image:
```bash
python image_compressor.py photo.jpg -o photo_compressed.jpg -q 75
```

Compress all images in a folder:
```bash
python image_compressor.py ./images -o ./compressed -q 80
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `-o` | Output file or directory | Overwrites input |
| `-q` | Quality (1–95) | `75` |
