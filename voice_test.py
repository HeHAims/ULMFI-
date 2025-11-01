# voice_test.py
from gtts import gTTS
import os

text = "Hello! The ULMFI system is now online."
tts = gTTS(text)
tts.save("ulmfi_voice.mp3")
os.system("start ulmfi_voice.mp3")  # plays the file on Windows
