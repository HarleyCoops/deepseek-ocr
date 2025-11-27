import os
import argparse
from pathlib import Path
from PIL import Image
from tqdm import tqdm
import concurrent.futures

def convert_single_image(file_path, output_dir, quality=95):
    """
    Converts a single JP2 image to JPG.
    """
    try:
        file_path = Path(file_path)
        output_filename = file_path.stem + ".jpg"
        output_path = Path(output_dir) / output_filename
        
        # Skip if exists
        if output_path.exists():
            return f"Skipped {file_path.name} (already exists)"

        # Open and convert
        # Note: PIL requires a plugin for JP2, usually provided by Pillow-linked libraries.
        # If fails, we might need 'opencv-python' or 'imageio'.
        with Image.open(file_path) as img:
            # Convert to RGB to ensure compatibility (JP2 can be RGBA or other modes)
            rgb_im = img.convert('RGB')
            rgb_im.save(output_path, 'JPEG', quality=quality)
            
        return None # Success
    except Exception as e:
        return f"Error converting {file_path.name}: {str(e)}"

def process_directory(input_dir, output_dir, num_workers=4):
    """
    Process all JP2 files in directory using a thread pool.
    """
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Find all JP2 files (case insensitive)
    files = list(input_path.glob('*.jp2')) + list(input_path.glob('*.JP2'))
    
    if not files:
        print(f"No JP2 files found in {input_dir}")
        return

    print(f"Found {len(files)} JP2 files. Converting to JPG in {output_dir}...")
    
    # Use ThreadPoolExecutor for I/O bound task
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_workers) as executor:
        # Create a future for each file
        futures = {executor.submit(convert_single_image, f, output_dir): f for f in files}
        
        # Process results with progress bar
        for future in tqdm(concurrent.futures.as_completed(futures), total=len(files)):
            result = future.result()
            if result:
                print(result) # Print error or skip message

    print("Conversion complete.")

def main():
    parser = argparse.ArgumentParser(description="Convert JP2 images to JPG format.")
    parser.add_argument("--input_dir", "-i", default="data/jp2", help="Input directory containing JP2 files")
    parser.add_argument("--output_dir", "-o", default="data/jpg", help="Output directory for JPG files")
    parser.add_argument("--workers", "-w", type=int, default=4, help="Number of parallel workers")
    
    args = parser.parse_args()
    
    process_directory(args.input_dir, args.output_dir, args.workers)

if __name__ == "__main__":
    main()

