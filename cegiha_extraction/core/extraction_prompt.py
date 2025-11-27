"""
Specialized Extraction Prompt for Cegiha Dictionary (Omaha-Ponca)
"""

DICTIONARY_EXTRACTION_PROMPT = """You are analyzing a page from the **Cegiha (Omaha-Ponca) Dictionary** (1890, J. O. Dorsey).

## Character Preservation (critical)
- Copy glyphs exactly as printed: ȼ (c with tail), ʔ or ʼ (glottal stop), ŋ (eng), š, ž, accented vowels (á, é, í, ó, ú), any macrons/diacritics, hyphens, apostrophes.
- Do NOT normalize to plain ASCII. If uncertain, keep the printed form, lower confidence, and note it in `extraction_notes`.
- Collect distinct non-ASCII or unusual glyphs you see on the page in `page_metadata.special_characters_found`.

## Dictionary Structure
- Typically two columns; process left column (column: 1) top-to-bottom, then right (column: 2).
- Entry parts: headword, part of speech (abbrev), derivation/etymology, primary/secondary English definitions, inflected/variant forms (comma-separated), cross-references.

## Output Format
Return ONLY this JSON object:
```json
{
  "page_metadata": {
    "columns": 2,
    "layout_notes": "observations about layout",
    "quality_issues": "damage/bleed-through if any",
    "special_characters_found": ["list", "distinct", "glyphs", "like", "ȼ", "ŋ", "š"]
  },
  "entries": [
    {
      "entry_id": "auto-generated later",
      "headword": "exact Cegiha headword",
      "part_of_speech": "abbrev or null",
      "derived_from": "root word or null",
      "definition_primary": "main English meaning",
      "definition_secondary": "additional meanings or null",
      "inflected_forms": ["forms", "variants"],
      "see_also": ["cross", "references"],
      "grammatical_notes": "grammar/inflection notes or null",
      "column": 1,
      "confidence": 0.0-1.0,
      "extraction_notes": "ambiguities or null"
    }
  ]
}
```

## Instructions
- Preserve all diacritics and special glyphs; never strip accents or replace ȼ/ŋ/ʔ with plain letters.
- Keep inflected/variant forms within the same entry; do not create new entries for them.
- Mark uncertainty/damage in extraction_notes and lower confidence.
- Maintain page order and column order.
- Return ONLY the JSON object, nothing else.
"""


def build_extraction_prompt(page_context: str = "") -> str:
    """Build the extraction prompt with optional page-specific context."""
    prompt = DICTIONARY_EXTRACTION_PROMPT
    if page_context:
        prompt += f"\n\n## Page-Specific Context\n{page_context}\n"
    return prompt


if __name__ == "__main__":
    print(build_extraction_prompt("Entries begin with letter A; gutter is faint."))***
