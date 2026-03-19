# Voice‑Activated Chatbot

This repository contains a voice‑controlled chatbot built using Python.  The bot listens to your spoken questions through a microphone, transcribes the audio into text, processes the request and then speaks a response.  In addition to answering general questions, it can tell jokes, celebrate birthdays and play local audio files.

## Features

* **Voice input and output** – The bot uses speech recognition to convert spoken input to text and text‑to‑speech to read its replies aloud.  If you prefer to work without a microphone or speakers you can disable voice functions and interact via the keyboard and terminal instead.
* **General‑knowledge answers** – With an optional language‑model API key the chatbot can send questions to a cloud‑based service and read back the answers.  Without a key it falls back to a small set of predefined responses.
* **Jokes and celebrations** – Say “tell me a joke” to hear a random joke or mention “birthday” to receive a birthday greeting.  Both the greeting and a sample birthday song can be customised.
* **Music player** – Ask the bot to “play a song” or “play music” and it will play a local audio file through the default audio device.  You can replace the sample MP3 with your own music file.

## Installation

1. **Clone the repository:**

   ```sh
   git clone https://github.com/Ashishh13/voice-activated-chatbot.git
   cd voice-activated-chatbot
   ```

2. **Install dependencies:**  The script relies on several Python packages.  Install them using pip:

   ```sh
   pip install speechrecognition pyttsx3 pyjokes playsound==1.2.2
   ```

   If you wish to enable general‑knowledge questions via an external language‑model API, also install the `openai` package:

   ```sh
   pip install openai
   ```

3. **Optional – configure an API key:**

   To allow the bot to answer arbitrary questions, sign up for a language‑model API account and generate an API key.  Pass the key to the `main()` function when running the script:

   ```python
   import voice_chatbot
   voice_chatbot.main(api_key="your‑secret‑key")
   ```

   If you don’t supply an API key the bot will use predefined responses for a few common questions.

## Usage

Run the script from a terminal using Python 3.  The bot will greet you, ask for your name and then start listening.  Say “stop” to exit.

```sh
python voice_chatbot.py
```

During a conversation you can ask general questions (if an API key is configured), request a joke, trigger a birthday greeting, or ask the bot to play a song.  To customise the greeting name or the audio files, edit the corresponding values in `voice_chatbot.py`.

### Disabling voice features

If you are running the script on a machine without a microphone or speakers you can disable voice input and output.  Set the global `use_voice` flag to `False` in the script; the bot will then prompt for text input and print its replies to the console.

## Project report

For a detailed walkthrough of how the project was conceived and built, see the `chatbot_project_report.md` file in this repository.  The report describes how to implement a similar voice‑activated chatbot using the PictoBlox block‑based environment and how to extend it with Python.

## Contributing

Contributions are welcome!  Feel free to submit issues or pull requests if you have ideas for new features, bug fixes or improvements to the documentation.

## License

This project is provided for educational purposes and is released under the MIT License.  See the `LICENSE` file for details.
