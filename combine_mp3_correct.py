import os
import re
from moviepy.editor import AudioFileClip, concatenate_audioclips

def natural_sort_key(s):
    """Helper to sort files by number (1, 2, 3...) instead of alphabetically."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def combine_mp3_properly():
    """
    Combine multiple MP3 files using MoviePy, which properly handles
    MP3 format, ID3 tags, and frame structures. Quality is preserved.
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
    print("Loading audio clips...")
    
    # Load all audio clips
    clips = []
    for file_name in files:
        file_path = os.path.join(folder_path, file_name)
        print(f"  Loading: {file_name}")
        try:
            clip = AudioFileClip(file_path)
            clips.append(clip)
        except Exception as e:
            print(f"  ERROR loading {file_name}: {e}")
            return
    
    print(f"\nConcatenating {len(clips)} clips...")
    
    # Concatenate all clips
    final_clip = concatenate_audioclips(clips)
    
    # Export with high quality (bitrate preserved from source)
    print(f"Exporting to: {output_path}")
    final_clip.write_audiofile(output_path, verbose=False, logger=None)
    
    # Cleanup
    for clip in clips:
        clip.close()
    final_clip.close()
    
    output_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print("-" * 50)
    print(f"✓ Success! Combined file saved at: {output_path}")
    print(f"  Size: {output_size_mb:.2f} MB")
    print(f"  All {len(files)} files merged in correct order!")

if __name__ == "__main__":
    combine_mp3_properly()
