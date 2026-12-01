import hashlib, math, struct
from pathlib import Path
from PIL import Image
import base64
import wave
from charset_normalizer import from_path

Mode = 1 #1 for text, 2 for files

Text = "Innovative creation"
Source = "Example Source//Cool Photo More Compressed.jpg"
Output = "Output//Sound.wav"

with open(Source, "rb") as file:
  content = file.read()
  print(content)
  data = content

def StringToBeeps(text_variable, filename="beeps.wav"):
  sample_rate = 44100
  beep_duration = 0.5

  with wave.open(filename, "w") as wav_file:
    wav_file.setnchannels(1)
    wav_file.setsampwidth(2)
    wav_file.setframerate(sample_rate)

    for char in str(text_variable):
      frequency = 200 + (ord(char) * 5)
      num_samples = int(sample_rate * beep_duration)
      for i in range(num_samples):
        value = int(
            32767.0
            * 0.5
            * math.sin(2.0 * math.pi * frequency * i / sample_rate)
        )
        wav_file.writeframesraw(struct.pack("<h", value))
  print(f"Encode file saved to {filename}")
StringToBeeps(data, Output)

