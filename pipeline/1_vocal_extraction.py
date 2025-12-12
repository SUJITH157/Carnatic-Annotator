# extract_vocals.py
import os, shutil, subprocess

def process_folder_with_audio(input_folder, output_folder=None):
    if output_folder is None:
        downloads = os.path.join(os.path.expanduser("~"), "Downloads")
        output_folder = os.path.join(downloads, "Carnatic_Vocals")
    os.makedirs(output_folder, exist_ok=True)
    supported_formats = [".wav", ".mp3", ".m4a"]

    for filename in os.listdir(input_folder):
        if not any(filename.lower().endswith(ext) for ext in supported_formats):
            continue
        input_file_path = os.path.join(input_folder, filename)
        stem = os.path.splitext(filename)[0]
        final_vocal_path = os.path.join(output_folder, f"{stem}_vocals.wav")
        if os.path.exists(final_vocal_path):
            print("Skipping, exists:", final_vocal_path); continue

        print("Extracting vocals:", filename)
        temp_output = os.path.join(input_folder, "temp_spleeter_output")
        cmd = ['spleeter', 'separate', '-i', input_file_path, '-p', 'spleeter:2stems', '-o', temp_output]
        try:
            subprocess.run(cmd, check=True)
            src = os.path.join(temp_output, stem, "vocals.wav")
            if os.path.exists(src):
                shutil.move(src, final_vocal_path)
                print("Saved:", final_vocal_path)
            else:
                print("Vocals not found for:", filename)
        except subprocess.CalledProcessError as e:
            print("Spleeter failed:", e)
        finally:
            shutil.rmtree(temp_output, ignore_errors=True)

if __name__ == "__main__":
    process_folder_with_audio(r"C:\Users\nandh\Downloads\Carnatic Music")
