import os
import re

def natural_sort_key(s):
    """Helper to sort files by number (1, 2, 3...) instead of alphabetically."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def combine_mp3_files():
    """
    Combine multiple MP3 files by directly concatenating their binary data.
    This preserves quality since no re-encoding happens.
    """
    folder_path = r"C:\Aud Combiner\Data"
    output_path = r"C:\Aud Combiner\combined_final.mp3"
    
    if not os.path.exists(folder_path):
        print(f"Error: The folder {folder_path} was not found.")
        return

    # Get and sort MP3 files
    files = [f for f in os.listdir(folder_path) if f.endswith('.mp3')]
    files.sort(key=natural_sort_key)
    
    if not files:
        print("No .mp3 files found in the folder.")
        return

    print(f"Processing {len(files)} files in {folder_path}...")
    
    # Open output file in binary write mode
    with open(output_path, 'wb') as outfile:
        for file_name in files:
            file_path = os.path.join(folder_path, file_name)
            print(f"Adding: {file_name}")
            
            # Read and concatenate binary data
            with open(file_path, 'rb') as infile:
                outfile.write(infile.read())
    
    output_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print("-" * 50)
    print(f"✓ Success! Combined file saved at: {output_path}")
    print(f"  Size: {output_size_mb:.2f} MB")

if __name__ == "__main__":
    combine_mp3_files()
