# Preprocessing: Image Conversion

DeepSeek-OCR works best with standard image formats like JPG or PNG. Many archival datasets (like scanned dictionaries) come in **JPEG 2000 (JP2)** format, which is high-quality but often slower to decode or incompatible with some vision encoders.

This module provides a pipeline to convert JP2 archives into clean JPGs ready for OCR.

## The Pipeline

1.  **Input**: Directory of `.jp2` images.
2.  **Process**: 
    *   Parallel processing (multithreading) for speed.
    *   Conversion to RGB (removing complex color profiles).
    *   Saving as high-quality JPEG.
3.  **Output**: Directory of `.jpg` images.

## Usage

### 1. Prepare Data
Place your raw JP2 files in `data/jp2/`.

### 2. Run Conversion script
```bash
python preprocessing/convert_images.py --input_dir data/jp2 --output_dir data/jpg
```

### 3. Verify
Check `data/jpg/` for the converted images. You can then point the OCR scripts to this directory.

## Performance
The script uses `concurrent.futures` to convert multiple images in parallel. On a modern CPU, this can speed up batch processing significantly.

