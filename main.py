import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import feedparser
import pyjokes
from transformers import pipeline
from gtts import gTTS
import pygame
import time
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

# Initialize the pygame mixer
pygame.mixer.init()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3') 

    # Load the MP3 file
    pygame.mixer.music.load("temp.mp3")

    # Play the MP3 file
    pygame.mixer.music.play()

    # Wait until the music finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)  

    pygame.mixer.music.unload()
    os.remove("temp.mp3")


def aiprocess(command):
    generator = pipeline("text-generation", model="gpt3")
    prompt = command
    result = generator(prompt, max_length=100, truncation=True)
    return result[0]['generated_text']


def processCommand(c):
    print(f"Processing command: {c.lower()}")  # Debugging

    if "open google" in c.lower().strip():
        speak("opening Google")
        webbrowser.open("https://www.google.com")
    elif "open youTube" in c.lower().strip():
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower().strip():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com") 
    elif "open linkedin" in c.lower().strip():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song] 
        webbrowser.open(link)

    elif "news" in c.lower():
        feed = feedparser.parse("https://feeds.bbci.co.uk/news/rss.xml")
        for entry in feed.entries:
            speak(entry['title'])

    elif "tell me a joke" in c.lower():
        joke = pyjokes.get_joke()
        print(joke)
        speak(joke)      

    else:
        #Let openAI handle the request
        output = aiprocess(c)
        print(output)
        speak(output)   
        # speak("I am sorry, I do not understand the command")

if __name__ == "__main__":
   speak("Initializing Jarvis....")
   while True:
    #listen for the wake word "Jarvis"
    #obtain audio from the microphone
    r = sr.Recognizer()
    print("Recognizing....")

    # recognize speech using google
    try:
        with sr.Microphone() as source:
            print("Listening....")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source, timeout=5, phrase_time_limit=20)

            word = r.recognize_google(audio)
            print(word)

        if(word.lower() == "jarvis"):
            speak("hey there..")

            # listen for commands
            with sr.Microphone() as source:
                print("Jarvis active....")
                audio = r.listen(source)
                command = r.recognize_google(audio)

                processCommand(command)


    except Exception as e:
        print("Error; {0}".format(e))


