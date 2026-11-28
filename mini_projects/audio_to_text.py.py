from pydub import AudioSegment

audio = AudioSegment.from_mp3("audio.mp3")
audio.export("audio.wav", format="wav")

import speech_recognition as sr

r = sr.Recognizer()

with sr.AudioFile("audio.wav") as source:
    audio = r.record(source)

text = r.recognize_google(audio)

print(text)