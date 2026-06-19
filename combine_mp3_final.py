import os
import re
import numpy as np
import librosa
import soundfile as sf
from pydub import AudioSegment
from pydub.utils import which
import imageio_ffmpeg

def natural_sort_key(s):
    """Helper to sort files by number (1, 2, 3...) instead of alphabetically."""
    return [int(text) if text.isdigit() else text.lower() for text in re.split('([0-9]+)', s)]

def combine_mp3_properly():
    """
    Combine multiple MP3 files using Librosa to load them properly,
    then reexport as MP3 using pydub for format compatibility.
    """
    # Set FFmpeg path from imageio_ffmpeg
    ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
    os.environ["PATH"] = os.path.dirname(ffmpeg_path) + os.pathsep + os.environ["PATH"]
    AudioSegment.converter = ffmpeg_path
    
    folder_path = r"C:\Aud Combiner\Data"
    output_path = r"C:\Aud Combiner\combined_final.mp3"
    temp_wav = r"C:\Aud Combiner\temp_combined.wav"
    
    if not os.path.exists(folder_path):
        print(f"Error: The folder {folder_path} was not found.")
        return

    # Get and sort MP3 files
    files = [f for f in os.listdir(folder_path) if f.endswith('.mp3')]
    files.sort(key=natural_sort_key)
    
    if not files:
        print("No .mp3 files found in the folder.")
        return

    print(f"Processing {len(files)} files...\n")
    
    # Load all audio clips - librosa auto-detects format and sample rate
    all_audio = []
    sample_rate = None
    
    for i, file_name in enumerate(files, 1):
        file_path = os.path.join(folder_path, file_name)
        print(f"  [{i}/{len(files)}] Loading: {file_name}")
        try:
            # Load with librosa (automatically handles MP3 decoding)
            audio, sr = librosa.load(file_path, sr=None)
            all_audio.append(audio)
            if sample_rate is None:
                sample_rate = sr
            elif sample_rate != sr:
                print(f"    WARNING: Sample rate mismatch! Using {sample_rate} Hz")
        except Exception as e:
            print(f"    ERROR loading {file_name}: {e}")
            return
    
    print(f"\nConcatenating {len(all_audio)} audio clips...")
    
    # Concatenate all audio arrays
    combined_audio = np.concatenate(all_audio)
    
    print(f"Saving temporary WAV: {temp_wav}")
    print(f"  Sample rate: {sample_rate} Hz")
    print(f"  Duration: {len(combined_audio) / sample_rate:.2f} seconds")
    
    # Save as WAV first
    sf.write(temp_wav, combined_audio, sample_rate)
    
    print(f"\nConverting to MP3: {output_path}")
    # Load WAV and export as MP3
    audio = AudioSegment.from_wav(temp_wav)
    audio.export(output_path, format="mp3", bitrate="320k")
    
    # Clean up temp file
    if os.path.exists(temp_wav):
        os.remove(temp_wav)
    
    output_size_mb = os.path.getsize(output_path) / (1024 * 1024)
    print("-" * 50)
    print(f"✓ Success! Combined file saved at: {output_path}")
    print(f"  Size: {output_size_mb:.2f} MB")
    print(f"  All {len(files)} files properly merged in correct order!")

if __name__ == "__main__":
    combine_mp3_properly()
