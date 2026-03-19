"""
Voice‑Activated Chatbot
=======================

This Python script demonstrates a simple voice‑activated chatbot.  It listens to
the user’s speech through the microphone, uses speech‑to‑text to convert the
audio into text, processes the query, and replies using text‑to‑speech.  If an
OpenAI API key is provided the bot can call ChatGPT to answer arbitrary
questions; otherwise it falls back to a small set of predefined answers.  The
script also recognises special commands such as telling jokes, playing a
birthday song, and playing a sample song.

Dependencies
------------

Before running this script you need to install a few Python packages.  On
Google Colab you can add a cell with the following code before running the
script:

```python
!pip install speechrecognition pyttsx3 pyjokes playsound==1.2.2 openai
```

On a local machine you can install the same packages using pip in a terminal:

```sh
pip install speechrecognition pyttsx3 pyjokes playsound==1.2.2 openai
```

If you don’t want to use ChatGPT leave the `api_key` argument as `None`.  To
enable ChatGPT responses sign up at https://platform.openai.com and create an
API key; then pass it into the `main()` function.

Usage
-----

Run the script from a Python interpreter.  The bot will greet you, ask your
name, and then listen for questions.  Say “stop” to exit.  If you are unable
to use a microphone set the global `use_voice` flag to `False` so that the
script prompts you to type your questions instead of listening.
"""

import os
import time
import importlib
import sys

try:
    import speech_recognition as sr  # type: ignore
except ImportError:
    raise ImportError(
        "Please install the 'speechrecognition' package: pip install speechrecognition"
    )

try:
    import pyttsx3  # type: ignore
except ImportError:
    raise ImportError(
        "Please install the 'pyttsx3' package: pip install pyttsx3"
    )

try:
    import pyjokes  # type: ignore
except ImportError:
    raise ImportError(
        "Please install the 'pyjokes' package: pip install pyjokes"
    )

try:
    from playsound import playsound  # type: ignore
except ImportError:
    raise ImportError(
        "Please install the 'playsound' package: pip install playsound==1.2.2"
    )

# OpenAI is optional.  It is imported inside functions when used.

# Set this flag to False to disable microphone and speaker usage.
use_voice: bool = True

# Initialise speech recogniser and TTS engine
recogniser = sr.Recognizer()
tts_engine = pyttsx3.init()

# Choose a voice (female if available)
for voice in tts_engine.getProperty("voices"):
    if "female" in voice.name.lower():
        tts_engine.setProperty("voice", voice.id)
        break
tts_engine.setProperty("rate", 150)

# Predefined question‑answer pairs used when ChatGPT is not available
predefined_answers: dict[str, str] = {
    "what is your name": "I am your friendly AI assistant.",
    "who created you": "I was created by a student using Python and AI.",
    "how are you": "I am just code, but I am doing great!",
    "what time is it": lambda: f"The current time is {time.strftime('%H:%M')}.",
}


def speak(text: str) -> None:
    """Speak the given text using the TTS engine.  If voice is disabled, print."""
    if use_voice:
        tts_engine.say(text)
        tts_engine.runAndWait()
    else:
        print(f"Bot: {text}")


def listen() -> str:
    """Listen to the user's speech and return a lower‑case string.  When voice
    is disabled this prompts the user for keyboard input."""
    if not use_voice:
        return input("You: ").strip().lower()

    with sr.Microphone() as source:
        # adjust for ambient noise to improve recognition accuracy
        recogniser.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening…")
        audio = recogniser.listen(source)
    try:
        query = recogniser.recognize_google(audio)
        return query.strip().lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand that.")
        return ""
    except sr.RequestError:
        speak("Sorry, there seems to be a network issue.")
        return ""


def handle_joke() -> None:
    """Tell a random joke using the pyjokes library."""
    joke = pyjokes.get_joke()
    speak(joke)


def handle_birthday(name: str) -> None:
    """Wish the user a happy birthday and attempt to play a birthday song."""
    speak(f"Happy birthday, {name}!")
    song_path = "happy_birthday.mp3"
    if os.path.exists(song_path):
        try:
            playsound(song_path)
        except Exception:
            speak("I attempted to play the birthday song, but an error occurred.")
    else:
        speak("I would play a song, but the file is missing.")


def handle_play_song() -> None:
    """Play a sample song from a local file.  Edit the path to your own MP3."""
    song_path = "sample_song.mp3"
    if os.path.exists(song_path):
        speak("Enjoy the music!")
        try:
            playsound(song_path)
        except Exception:
            speak("I attempted to play the song, but an error occurred.")
    else:
        speak("Sorry, I cannot find the song file.")


def get_chatgpt_response(prompt: str, api_key: str) -> str:
    """Query OpenAI's ChatGPT and return the response.  Requires the 'openai'
    package and a valid API key.  Any exceptions are returned as error strings."""
    try:
        import openai  # type: ignore
    except ImportError:
        return "The openai package is not installed.  Please install it to use ChatGPT."

    openai.api_key = api_key
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful voice assistant."},
                {"role": "user", "content": prompt},
            ],
        )
        return completion.choices[0].message["content"].strip()
    except Exception as e:
        return f"Error communicating with ChatGPT: {e}"


def respond_to_query(query: str, api_key: str | None, user_name: str) -> None:
    """Process the user's query and generate a response.  Special commands take
    precedence; otherwise the query is sent to ChatGPT if an API key is provided
    or matched against predefined answers."""
    # special commands
    if "joke" in query:
        handle_joke()
        return
    if "birthday" in query:
        handle_birthday(name=user_name)
        return
    if "play a song" in query or "play music" in query:
        handle_play_song()
        return

    # ChatGPT fallback
    if api_key:
        response = get_chatgpt_response(query, api_key)
    else:
        response: str | None = None
        for key, value in predefined_answers.items():
            if key in query:
                response = value() if callable(value) else value
                break
        if response is None:
            response = "I am sorry, I don't know the answer to that yet."
    speak(response)


def greet_user() -> str:
    """Ask for and return the user's name.  If none is provided a default name
    is used."""
    speak("Hello! I am your AI chatbot. What is your name?")
    name = listen()
    if name:
        speak(f"Nice to meet you, {name}!")
        return name
    speak("I will just call you my friend.")
    return "friend"


def main(api_key: str | None = None) -> None:
    """Run the chatbot in a loop until the user says 'stop'.  Provide an
    OpenAI API key to enable ChatGPT responses."""
    user_name = greet_user()
    speak("Ask me anything, or tell me to play a song or tell a joke! Say 'stop' to end.")
    while True:
        query = listen()
        if not query:
            continue
        if "stop" in query:
            speak("Goodbye!")
            break
        respond_to_query(query, api_key, user_name)


if __name__ == "__main__":
    # To use ChatGPT, replace None with your OpenAI API key, e.g. "sk-..."
    main(api_key=None)