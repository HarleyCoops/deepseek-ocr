# Setup Guide for DeepSeek-OCR

This guide provides step-by-step instructions to set up the DeepSeek-OCR environment using best practices. We recommend using a virtual environment to manage dependencies.

## Prerequisites

- **Python 3.8+** (Python 3.12 recommended as per original docs)
- **CUDA 11.8+** (for GPU acceleration)
- **Git**

## Option 1: Using Conda (Recommended)

Conda is excellent for managing both Python versions and system-level dependencies like CUDA.

1.  **Create a new Conda environment:**

    ```bash
    conda create -n deepseek-ocr python=3.12.9 -y
    conda activate deepseek-ocr
    ```

2.  **Install PyTorch and vLLM:**

    Depending on your CUDA version, install the appropriate PyTorch and vLLM versions. For CUDA 11.8:

    ```bash
    pip install torch==2.6.0 torchvision==0.21.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu118
    pip install vllm-0.8.5+cu118-cp38-abi3-manylinux1_x86_64.whl
    # Note: You may need to download the vllm wheel manually if the pip install fails directly.
    # Check: https://github.com/vllm-project/vllm/releases/tag/v0.8.5
    ```

3.  **Install Project Dependencies:**

    Navigate to the project root and install the remaining requirements:

    ```bash
    pip install -r requirements.txt
    pip install flash-attn==2.7.3 --no-build-isolation
    ```

## Option 2: Using Python venv

If you prefer standard Python tools:

1.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: venv\Scripts\activate
    ```

2.  **Install Dependencies:**

    Follow step 2 and 3 from the Conda section above to install PyTorch, vLLM, and other requirements.

## Verifying Installation

To ensure everything is set up correctly, you can run a quick test script.

1.  Navigate to `DeepSeek-OCR-master/DeepSeek-OCR-hf` (for Hugging Face version) or `DeepSeek-OCR-master/DeepSeek-OCR-vllm` (for vLLM version).
2.  Run the help command or a simple inference script to check imports:

    ```bash
    python -c "import torch; print(f'Torch version: {torch.__version__}, CUDA available: {torch.cuda.is_available()}')"
    ```

## Troubleshooting

- **vLLM Compatibility:** Ensure your `vllm` version matches your CUDA and PyTorch versions.
- **Flash Attention:** Installing `flash-attn` can sometimes require a C++ compiler. Ensure you have build tools installed if you encounter errors.

