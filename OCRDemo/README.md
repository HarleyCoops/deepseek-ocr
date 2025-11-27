# OCRDemo: Interactive Web UI

This directory contains a Gradio-based web application to interactively test DeepSeek-OCR.

## Features
- **Upload Images**: Drag and drop images for processing.
- **Select Modes**: Choose between Document extraction, Table parsing, Chemical formulas, and more.
- **Visual Feedback**: See bounding boxes overlaid on the original image.
- **Advanced Settings**: Tweak model parameters like resolution and cropping.

## Usage

1. **Install Dependencies**:
   Ensure you have installed the project requirements plus `gradio`:
   ```bash
   pip install gradio
   ```

2. **Run the App**:
   Navigate to the project root and run:
   ```bash
   python OCRDemo/app.py
   ```

3. **Access the UI**:
   Open your browser to `http://localhost:7860`.

## Demo Modes
- **Document ➔ Markdown**: Full text extraction preserving structure.
- **Chart Deep Parsing**: Extracts data from charts into HTML tables.
- **Plain Text**: Fast, unformatted text extraction.
- **Multilingual**: Specialized mode for mixed-language documents.

