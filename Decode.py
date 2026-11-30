import struct
import wave
import numpy as np

WAVFile = "Sound.wav"

def BeepsToString(filename):
  sample_rate = 44100
  beep_duration = 1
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


RecoveredText = BeepsToString("Sound.wav")
print(f"Decoded string: {RecoveredText}")

#Check
if RecoveredText == "Pneumonoultramicroscopicsilicovolcanoconiosis": print("Passed")
else: print("Failed")
