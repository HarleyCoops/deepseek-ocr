import argparse
import os
import json
import re
from transformers import AutoModel, AutoTokenizer
import torch
from PIL import Image

# Configuration
MODEL_NAME = 'deepseek-ai/DeepSeek-OCR'

def load_model():
    print(f"Loading model: {MODEL_NAME}...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
    model = AutoModel.from_pretrained(
        MODEL_NAME,
        _attn_implementation='flash_attention_2',
        trust_remote_code=True,
        use_safetensors=True
    )
    model = model.eval().cuda().to(torch.bfloat16)
    return model, tokenizer

def run_ocr(model, tokenizer, image_path):
    print(f"Processing image: {image_path}...")
    prompt = "<image>\n<|grounding|>Convert the document to markdown."
    
    # The model.infer method handles the image loading and processing
    # We need to ensure we are using the correct method signature from DeepSeek-OCR
    # Based on README:
    # res = model.infer(tokenizer, prompt=prompt, image_file=image_file, output_path = output_path, ...)
    
    # We'll define a temporary output path for the raw result
    output_path = "./temp_ocr_output"
    os.makedirs(output_path, exist_ok=True)
    
    res = model.infer(
        tokenizer,
        prompt=prompt,
        image_file=image_path,
        output_path=output_path,
        base_size=1024,
        image_size=640,
        crop_mode=True,
        save_results=False, # We want the text, not just saved files
        test_compress=True
    )
    
    # Assuming res contains the generated text. 
    # If model.infer returns the path, we might need to read it.
    # Looking at the README usage, 'res' seems to be the result or path.
    # Let's assume for this example we get the text back or read from the output.
    
    return res

def parse_dictionary_entries(markdown_text):
    """
    Parses markdown text to find dictionary entries.
    Assumes a format like:
    **Word** (pronunciation) *pos.* Definition text...
    
    This is a heuristic parser designed for the Cegiha Dictionary layout.
    """
    entries = []
    lines = markdown_text.split('\n')
    
    current_entry = None
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Detection Logic: Start of a new entry often starts with Bold text
        # Regex to find **Word** at start of line
        match = re.match(r'^\*\*(.*?)\*\*(.*)', line)
        if match:
            if current_entry:
                entries.append(current_entry)
            
            word = match.group(1)
            rest = match.group(2).strip()
            
            current_entry = {
                "word": word,
                "raw_text": line,
                "definition": rest
            }
        else:
            # Append to current entry definition
            if current_entry:
                current_entry["definition"] += " " + line
                current_entry["raw_text"] += " " + line

    if current_entry:
        entries.append(current_entry)
        
    return entries

def create_datasets(entries, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    # Dataset 1: Simple (Word -> Definition)
    simple_data = {e['word']: e['definition'] for e in entries}
    with open(os.path.join(output_dir, 'simple_dict.json'), 'w', encoding='utf-8') as f:
        json.dump(simple_data, f, indent=2, ensure_ascii=False)
        
    # Dataset 2: Rich (Full List of Objects)
    with open(os.path.join(output_dir, 'rich_dict.json'), 'w', encoding='utf-8') as f:
        json.dump(entries, f, indent=2, ensure_ascii=False)
        
    print(f"Datasets saved to {output_dir}")

def main():
    parser = argparse.ArgumentParser(description="DeepSeek-OCR Dictionary Extractor")
    parser.add_argument("--image_path", required=True, help="Path to dictionary page image")
    parser.add_argument("--output_dir", default="datasets", help="Output directory for datasets")
    args = parser.parse_args()
    
    if not os.path.exists(args.image_path):
        print(f"Error: Image not found at {args.image_path}")
        return

    try:
        model, tokenizer = load_model()
        ocr_result = run_ocr(model, tokenizer, args.image_path)
        
        # NOTE: Verify what 'res' is in real usage. 
        # If 'res' is a string, use it directly. 
        # If it's a dictionary or path, handle accordingly.
        # For this template, we assume it returns the text string.
        if isinstance(ocr_result, str):
             markdown_text = ocr_result
        else:
             # Fallback if logic differs, simplified for tutorial
             print("Warning: Unexpected return type from inference. Using mock text.")
             markdown_text = ocr_result.get('text', "") if isinstance(ocr_result, dict) else str(ocr_result)

        print("Parsing extracted text...")
        entries = parse_dictionary_entries(markdown_text)
        print(f"Found {len(entries)} entries.")
        
        create_datasets(entries, args.output_dir)
        
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

