# Running Inference with DeepSeek-OCR

DeepSeek-OCR supports two main inference modes: **vLLM** (optimized for speed/production) and **Hugging Face Transformers** (easier for research/experimentation).

## 1. vLLM Inference (Recommended for Speed)

vLLM provides high-throughput inference.

### Setup
Navigate to the vLLM directory:
```bash
cd DeepSeek-OCR-master/DeepSeek-OCR-vllm
```

### Configuration
Edit `config.py` to set your input and output paths.

### Running Scripts
- **Single Image:**
  ```bash
  python run_dpsk_ocr_image.py
  ```
- **PDF Processing:**
  ```bash
  python run_dpsk_ocr_pdf.py
  ```
- **Batch Evaluation:**
  ```bash
  python run_dpsk_ocr_eval_batch.py
  ```

## 2. Hugging Face Transformers Inference

Useful for understanding the model architecture or simpler integration.

### Setup
Navigate to the HF directory:
```bash
cd DeepSeek-OCR-master/DeepSeek-OCR-hf
```

### Running Inference
You can run the provided script:
```bash
python run_dpsk_ocr.py
```

### Code Example
Here is a minimal example to run in your own script:

```python
from transformers import AutoModel, AutoTokenizer
import torch

model_name = 'deepseek-ai/DeepSeek-OCR'

# Load Model and Tokenizer
tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
model = AutoModel.from_pretrained(
    model_name, 
    _attn_implementation='flash_attention_2', 
    trust_remote_code=True, 
    use_safetensors=True
)
model = model.eval().cuda().to(torch.bfloat16)

# Define Prompt and Image
prompt = "<image>\n<|grounding|>Convert the document to markdown."
image_file = 'path/to/your/image.jpg'
output_path = './output'

# Run Inference
res = model.infer(
    tokenizer, 
    prompt=prompt, 
    image_file=image_file, 
    output_path=output_path, 
    base_size=1024, 
    image_size=640, 
    crop_mode=True, 
    save_results=True, 
    test_compress=True
)
```

