import hashlib, math, struct
from pathlib import Path
from PIL import Image
import base64
import wave
from charset_normalizer import from_path
import ast
import numpy as np


print("Text/File encoder and decoder to WAV File")
print("May take a long time for a large file \n")

try: Mode = int(input("1 for text, 2 for files \nSelect Mode:")) #1 for text, 2 for files
except:
  print("Invalid Mode")
  input()
  exit()

if Mode == 2:
  Source = input("Input Source File: ")
  with open(Source, "rb") as file:
    content = file.read()
    print(content)
    data = content
elif Mode == 1:
  data = input("Input Text: ")
else:
  print("Invalid mode")
  input()
  exit()
Output = input("Enter wav destination\n(Including the filetype, Example: Output//Sound.wav\n > ")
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
  print(f"Encoded file saved to {filename}")
StringToBeeps(data, Output)

# ------------------------ Decode -------------------------

WAVFile = Output
if Mode == 2: SaveTo = input("Enter output destination\n(Including the filetype, Example: Output//Decoded Photo.jpg)\n> ") #The file type must match as the Input Source

def BeepsToString(filename):
  sample_rate = 44100
  beep_duration = 0.5
  samples_per_beep = int(sample_rate * beep_duration)

  decoded_chars = []

  with wave.open(filename, "r") as wav_file:
    total_frames = wav_file.getnframes()
    for _ in range(0, total_frames, samples_per_beep):
      raw_data = wav_file.readframes(samples_per_beep)

      if len(raw_data) < samples_per_beep * 2:
        break

      audio_samples = np.array(
          struct.unpack(f"<{samples_per_beep}h", raw_data)
      )

      fft_spectrum = np.abs(np.fft.rfft(audio_samples))
      frequencies = np.fft.rfftfreq(len(audio_samples), 1.0 / sample_rate)
      dominant_freq = frequencies[np.argmax(fft_spectrum)]

      #frequency = 200 + (ord(char) * 5)
      ascii_val = round((dominant_freq - 200) / 5)

      decoded_chars.append(chr(ascii_val))

  return "".join(decoded_chars)


RecoveredText = BeepsToString(WAVFile)
print(f"Decoded string: {RecoveredText}")

#Final Output

if Mode == 1:print(f"Decoded Text: {RecoveredText}")
else:
  with open(SaveTo, "wb") as file: file.write(ast.literal_eval(RecoveredText))