# Dictionary Extraction Pipeline

This guide explains how to build a pipeline to extract dictionary entries from scanned pages into structured datasets (JSON/CSV), replicating a typical OCR-to-Dataset workflow.

## Overview

The pipeline consists of three main stages:
1.  **OCR Processing**: Converting raw images of dictionary pages into structured text (Markdown) using DeepSeek-OCR.
2.  **Parsing & Extraction**: analyzing the Markdown text to identify distinct entries (Headwords, Definitions, etc.).
3.  **Dataset Formatting**: Saving the extracted data into different formats (e.g., a simple "Word-Definition" dataset and a detailed "Full Entry" dataset).

## The Pipeline

### Stage 1: OCR with DeepSeek-OCR

We use DeepSeek-OCR to get high-quality Markdown from the dictionary pages. Dictionaries are complex layouts (multiple columns, bold headers), so a VLM like DeepSeek-OCR is superior to traditional OCR (Tesseract).

**Prompt:**
```
<image>\n<|grounding|>Convert the document to markdown.
```

### Stage 2: Parsing the Output

Once we have the Markdown, we typically see a structure like:
- **Headwords** are often Bold (`**Word**`).
- **Definitions** follow the headword.
- **Part of Speech** might be italicized (`*v.*`, `*n.*`).

We can write a parser to walk through the Markdown lines and structure this data.

### Stage 3: Dataset Generation

We can generate different datasets for different use cases:
1.  **Simple Dataset (`simple_dict.json`)**: Key-Value pairs of `{"word": "definition"}`. Good for simple lookups.
2.  **Rich Dataset (`rich_dict.json`)**: List of objects with metadata `[{"word": "...", "pos": "...", "definition": "...", "page": 1}]`. Good for NLP training.

## Example Implementation

See `examples/dictionary_extractor.py` for a reference implementation.

### Prerequisites
- DeepSeek-OCR installed (see [Setup Guide](01_setup.md)).
- A dictionary page image (e.g., `assets/show1.jpg` or your own).

### Running the Example

```bash
python examples/dictionary_extractor.py --image_path path/to/dictionary_page.jpg --output_dir datasets
```

