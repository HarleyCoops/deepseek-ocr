# Cegiha (Omaha–Ponca) Dictionary Extraction

Pipeline adapted from Dakota1890 to process the 1890 Cegiha dictionary (Dorsey) with Claude Sonnet 4.5 and Anthropic vision.

## What’s here
- `run_extraction.py` — end-to-end runner (convert JP2 → JPEG, extract with Claude, build datasets).
- `core/` — prompt + processors (`page_processor.py`, `claude_page_processor.py`, `advanced_page_processor.py`, `extraction_prompt.py`).
- `tools/image_converter.py` — JP2 → JPEG/optimized JPEG.
- `schemas/` — dictionary/grammar schemas (dictionary is Cegiha-ready; grammar still Dakota-labeled if you need it).
- `datasets/` — guardrails, task builders, dataset builder.
- `data/` (created at runtime) — processed images, extractions, reasoning traces, training datasets.

## Current status
- JP2s converted: see `data/processed_images/*.jpg`.
- Claude extractions: `data/extracted/page_001.json` … (front matter has 0 entries; start later for real content).
- Reasoning traces: `data/reasoning_traces/page_001_claude_response.txt` …  
- Alphabet draft: `data/cegiha_alphabet.json` (from djvu text; extend with Claude outputs as you extract).

## Run it (sample 15 pages)
```bash
# ensure ANTHROPIC_API_KEY is set in your environment or .env
python cegiha_extraction/run_extraction.py \
  --input cegihalanguageth00dorsuoft_jp2 \
  --processed data/processed_images \
  --extracted data/extracted \
  --datasets data/training_datasets \
  --start-page 10 --end-page 24 \
  --thinking-budget 4096
```
Notes:
- Use `--skip-conversion` after first run (JPEGs are in `data/processed_images`).
- Front matter (pages 1–9) yields zero entries; start where dictionary begins.

## Extraction prompt (highlights)
- Preserve glyphs exactly: ȼ, ʔ/ʼ, ŋ, š, ž, á/é/í/ó/ú, hyphens, apostrophes.
- `page_metadata.special_characters_found` lists any non-ASCII glyphs seen.
- JSON output per entry: `headword`, `part_of_speech`, `derived_from`, `definition_primary/secondary`, `inflected_forms`, `see_also`, `grammatical_notes`, `column`, `confidence`, `extraction_notes`.

## File structure (key paths)
```
cegiha_extraction/
  run_extraction.py
  core/
    extraction_prompt.py
    page_processor.py
    claude_page_processor.py
    advanced_page_processor.py
  tools/image_converter.py
  schemas/
    dictionary_schema.py
    grammar_schema.py   # Dakota-labeled; unused unless you process grammar pages
  datasets/
    training_dataset_builder.py
    task_generator.py
    orthography.py
data/
  processed_images/         # JPEGs from JP2
  extracted/                # page_XXX.json
  reasoning_traces/         # page_XXX_claude_response.txt
  training_datasets/        # sft_train/valid, rl_tasks
```

## Simple TikZ-style pipeline sketch
(render in LaTeX; uses the actual JPEG path as a caption reference)
```latex
\\begin{tikzpicture}[node distance=1.4cm, >=stealth]
\\tikzstyle{step}=[rectangle, rounded corners, draw=black, fill=gray!10, inner sep=6pt]
\\node[step] (jp2) {JP2 scans\\\\(cegihalanguageth00dorsuoft_jp2)};
\\node[step, right=2.6cm of jp2] (jpeg) {JPEGs\\\\(data/processed_images/cegihalanguageth00dorsuoft_0120.jpg)};
\\node[step, right=2.6cm of jpeg] (claude) {Claude Sonnet 4.5\\\\prompt: Cegiha dictionary};
\\node[step, right=2.6cm of claude] (json) {Structured JSON\\\\(data/extracted/page_012.json)};
\\node[step, right=2.6cm of json] (ds) {Datasets\\\\(data/training_datasets/)};
\\draw[->] (jp2) -- (jpeg) node[midway, above]{image_converter};
\\draw[->] (jpeg) -- (claude) node[midway, above]{page_processor};
\\draw[->] (claude) -- (json) node[midway, above]{parsing + validation};
\\draw[->] (json) -- (ds) node[midway, above]{dataset builder};
\\end{tikzpicture}
```

## Quick checks
- Ensure `ANTHROPIC_API_KEY` is set before extraction.
- Verify `data/processed_images` has the expected JPEG count (830 JP2s in source).
- Inspect a reasoning trace: `data/reasoning_traces/page_012_claude_response.txt`.
- Inspect a parsed page: `data/extracted/page_012.json`.

## Next steps
- Run extraction starting at the first dictionary page with entries (skip front matter).
- Extend `data/cegiha_alphabet.json` by unioning characters from Claude outputs.
- Tighten POS expansion/cross-references as we see real pages.
