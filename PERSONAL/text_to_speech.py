from gtts import gTTS

text = input("Enter the text you want to convert to speech: ")

tts = gTTS(text=text, lang =input("Enter the language code (e.g., 'en' for English, 'es' for Spanish): "))


tts.save("output.mp3")

print("Audio file 'output.mp3' has been created successfully.")