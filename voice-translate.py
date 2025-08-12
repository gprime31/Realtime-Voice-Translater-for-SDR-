import sounddevice as sd
import numpy as np
import whisper
from googletrans import Translator

def list_devices():
    print("\nAvailable audio input devices:\n")
    devices = sd.query_devices()
    input_devices = []
    for idx, dev in enumerate(devices):
        if dev['max_input_channels'] > 0:
            print(f"{idx}: {dev['name']}")
            input_devices.append(idx)
    return input_devices

def record_audio(device_index, duration=5, samplerate=16000):
    print("Translating...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate,
                   channels=1, dtype=np.float32, device=device_index)
    sd.wait()
    return audio.flatten()

def main():
    print("Loading Whisper model...")
    model = whisper.load_model("small")  # Change model size as you want

    translator = Translator()

    input_devices = list_devices()
    device_index = int(input("\nEnter the device number you want to use: "))

    print("\nStarting live translation. Press Ctrl+C to stop.\n")
    try:
        while True:
            audio_np = record_audio(device_index)
            result = model.transcribe(audio_np, fp16=False)
            original_text = result["text"].strip()
            if original_text:
                translated_text = translator.translate(original_text, dest="en").text
                print(f"[{original_text}] → [{translated_text}]")
    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
    main()


