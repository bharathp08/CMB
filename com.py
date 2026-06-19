import os
import re
from pydub import AudioSegment

def natural_sort_key(s):
    """Helper to sort files by number (1, 2, 3...) instead of alphabetically."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def combine_specific_folder():
    # The specific path to your data
    folder_path = r"C:\Aud Combiner\Data"
    output_path = r"C:\Aud Combiner\combined_final.mp3"
    
    # Check if folder exists
    if not os.path.exists(folder_path):
        print(f"Error: The folder {folder_path} was not found.")
        return

    # 1. Get and sort the files
    files = [f for f in os.listdir(folder_path) if f.endswith('.mp3')]
    files.sort(key=natural_sort_key)
    
    if not files:
        print("No .mp3 files found in the folder.")
        return

    combined = AudioSegment.empty()

    print(f"Processing {len(files)} files in {folder_path}...")

    # 2. Loop through and add them up
    for file_name in files:
        file_path = os.path.join(folder_path, file_name)
        print(f"Adding: {file_name}")
        audio = AudioSegment.from_mp3(file_path)
        combined += audio

    # 3. Export to the same main directory
    combined.export(output_path, format="mp3")
    print("-" * 30)
    print(f"Success! Final file saved at: {output_path}")

if __name__ == "__main__":
    combine_specific_folder()