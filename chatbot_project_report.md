# Building a Voice‑Activated Chatbot Project

This report walks you through how to make your own voice‑activated chatbot.  It has two parts:

* **PictoBlox implementation:** Using STEMpedia’s PictoBlox software and its Artificial Intelligence extensions to build a chatbot that understands speech, responds with pre‑programmed answers, celebrates birthdays and plays sounds.  The key parts of the process are taken from STEMpedia documentation and project guides.
* **Python/Colab implementation:** A more flexible Python version of the project that runs in Google Colab or on a local machine.  This implementation uses the `speech_recognition` and `pyttsx3` libraries for speech‑to‑text and text‑to‑speech, plus an optional integration with OpenAI’s ChatGPT API to generate creative answers.  The code has been provided as a separate Python file (`voice_chatbot.py`).

## 1. Understanding PictoBlox’s Speech Recognition and ChatGPT Extensions

PictoBlox offers several AI extensions that make it easy to build voice‑aware projects without writing code.  The **Speech Recognition** extension records a short snippet of speech, sends it to the cloud and returns the recognised text.  STEMpedia’s documentation summarises how the technology works: speech recognition records audio, breaks it down into consonants and vowels, uses a word database to identify words and sentences and returns the text【542219570550958†L190-L205】.  The extension provides Python functions such as `setthreshold()` to filter background noise, `analysespeech()` to record and convert speech to text, and `speechresult()` to get the last recognised result【542219570550958†L307-L327】.

The **ChatGPT** extension lets PictoBlox projects send requests to the ChatGPT API.  STEMpedia’s documentation notes that you can adjust the *creativity* level of responses (from 0 to 1) to control how imaginative the answers are【191156348516215†L194-L197】.  Another block sets the maximum length of the response, and there is a block that sends a user’s input to ChatGPT and stores the AI response【191156348516215†L194-L210】.  Built‑in blocks let you define text, get synonyms/antonyms, translate sentences, extract parts of speech and more【191156348516215†L201-L247】.

## 2. Building the Chatbot in PictoBlox

### 2.1 Prerequisites and setup

STEMpedia’s project guide “Make your Own Smart AI Chatbot Using Speech Recognition” lists the hardware and software requirements: a laptop or desktop with a camera, the latest version of PictoBlox and a stable internet connection【364386203969537†L129-L139】.  Start by opening PictoBlox, logging in and adding the **Artificial Intelligence** and **Text‑to‑Speech** extensions【364386203969537†L146-L156】.

### 2.2 Creating the stage

To make the chatbot appealing you need to set up a sprite (character) and backdrop.  The guide suggests adding **Abby** as the sprite and selecting a suitable backdrop【364386203969537†L160-L169】.  Any sprite or background may be chosen.

### 2.3 Writing the script

The project script uses event‑driven blocks:

1. When the green flag is clicked, the chatbot introduces itself (“Hello, I am Abby your friend!”) using a Text‑to‑Speech *speak* block【364386203969537†L185-L191】.
2. It then asks for the user’s name and records the response using the **recognise speech for (n) secs in (language)** block【364386203969537†L193-L195】.  The result is stored in a variable (e.g., `Name`) for future use【364386203969537†L196-L207】.
3. Inside a `forever` loop, the bot prompts the user with “What’s on your mind <Name>?” and listens for a question using the speech‑recognition block【364386203969537†L211-L224】.
4. An `if‑else` structure compares the recognised speech with predefined questions.  For example, if the user says “Who am I?”, the bot responds with “You are <Name>”【364386203969537†L226-L244】.  Multiple question–answer pairs can be added.
5. A default branch catches unknown questions and says “Sorry! I don’t understand it yet”【364386203969537†L271-L277】.

### 2.4 Adding special events

The guide encourages making the bot more than a Q&A machine.  A custom “birthday” event is implemented as follows:

1. When the speech matches “It’s my birthday”, change the backdrop to a party scene using the **switch backdrop** block【364386203969537†L256-L261】.
2. Use a `speak` block to wish the user “Happy Birthday <Name>”【364386203969537†L262-L264】.
3. Play the birthday song by choosing a “Birthday” sound in the Sounds tab and triggering it with the **play sound until done** block【364386203969537†L265-L269】.

You can apply the same pattern to other custom triggers.  For example, detect the keyword “joke” and play a joke recorded in the Sounds tab, or use the ChatGPT extension to request a joke from the API and speak it back to the user.

### 2.5 Making the character talk

To give the sprite a lively appearance, the guide suggests adding a secondary script that switches the sprite’s costumes rapidly (e.g., every 0.5 seconds) using a **next costume** block inside a `forever` loop【364386203969537†L286-L290】.  This simple animation makes it look like the character is talking while the chatbot speaks.

### 2.6 Summary

By following these steps you can build a functional voice‑activated chatbot in PictoBlox.  The Speech Recognition extension converts spoken questions into text, the script matches them against predefined phrases, the Text‑to‑Speech extension reads responses aloud and additional blocks enable music, jokes and birthday celebrations.  This project is great for beginners because it demonstrates core AI concepts like speech recognition and natural language processing while still being accessible.

## 3. Going Beyond: A Python/Colab Chatbot with Extra Innovations

PictoBlox makes it easy to prototype, but you may want more flexibility: calling a generative AI to answer arbitrary questions, handling custom commands or integrating with other Python modules.  The provided Python script (`voice_chatbot.py`) demonstrates how to build a similar chatbot using open‑source libraries.  Here are the key design choices:

| Component | Description & Rationale |
| --- | --- |
| **Speech‑to‑text** | Uses the `speech_recognition` library.  The library records audio via the microphone, sends it to an online speech‑to‑text service (Google’s free API) and returns the transcribed text.  PictoBlox’s Speech Recognition extension follows the same workflow: it records audio, breaks it into phonemes and uses a database to map them into words【542219570550958†L190-L205】. |
| **Text‑to‑speech** | Uses the `pyttsx3` library.  Unlike PictoBlox’s Text‑to‑Speech extension, `pyttsx3` runs offline by wrapping the native TTS engine on Windows, macOS or Linux.  This avoids network latency and allows you to change voices or speech rate programmatically. |
| **Question answering** | The script includes a small dictionary of predefined Q&A pairs.  When the user asks a question that matches one of the keys (e.g., “what time is it”), the corresponding answer is used.  For unknown questions, the script can send the query to OpenAI’s ChatGPT API if the user provides an API key.  The ChatGPT extension in PictoBlox offers similar functionality and allows you to adjust the creativity of the responses【191156348516215†L194-L197】. |
| **Custom commands** | The script listens for phrases containing “joke”, “birthday” or “play a song”.  When these are detected it calls helper functions to tell a joke via the `pyjokes` library, wish the user a happy birthday (and play a `happy_birthday.mp3` file if present) or play a sample MP3 file.  These features mirror PictoBlox’s birthday celebration event【364386203969537†L248-L269】 and can be extended to control IoT devices or perform web searches. |
| **Personalisation** | At startup the bot asks for the user’s name and stores it for future responses (“Hello, `<Name>`”).  In PictoBlox you store the name in a variable after speech recognition【364386203969537†L196-L207】; the Python script does the same. |

### 3.1 Running the Python script

1. **Set up the environment:** Install the required packages listed in `requirements.txt` or run `pip install speechrecognition pyttsx3 pyjokes playsound==1.2.2 openai`.
2. **Obtain audio files (optional):** Place an MP3 file named `happy_birthday.mp3` in the same directory to play a birthday song, and a `sample_song.mp3` to support the “play a song” command.  If the files are missing the bot will simply speak a message instead of playing music.
3. **Run the script:** Execute `python voice_chatbot.py`.  The bot greets you, asks for your name, and then listens for commands.  Say “stop” to exit.
4. **Enable ChatGPT responses (optional):** If you have an OpenAI API key, open the script in a text editor and change `main(api_key=None)` at the bottom to your key (e.g., `main(api_key='sk-...')`).  When an unknown question is asked the bot will send it to the API and speak the response.  Without a key the bot uses predefined answers.
5. **Disable voice mode (optional):** If you run the script in an environment without a microphone or speakers, change `use_voice = True` to `False` near the top.  The bot will ask you to type your questions and will print its responses.

### 3.2 Extending the project

The modular design of the Python chatbot makes it easy to add new features:

* **More commands:** Extend the `respond_to_query()` function with additional `if` blocks.  For example, detect the phrase “tell me the weather” and fetch weather data from an API.
* **IoT integration:** Use Python libraries like `gpiozero` (for Raspberry Pi) or HTTP requests to control smart devices (lights, fans, etc.) when the user speaks commands.
* **Natural language processing:** Integrate spaCy or NLTK to parse the user’s query and perform sentiment analysis or part‑of‑speech tagging.  PictoBlox’s ChatGPT extension includes blocks for extracting nouns, verbs and adjectives【191156348516215†L238-L247】.  You can replicate similar functionality in Python for deeper understanding.
* **Data logging:** Store the conversation history in a file or database for later analysis.

## 4. Publishing to GitHub

Once you are satisfied with your chatbot project you can push it to GitHub so that others can try it and provide feedback.  Here is a high‑level procedure:

1. **Create a repository:** Log in to your GitHub account and create a new repository (e.g., `voice‑chatbot`).  Initialise it with a README if you like.
2. **Add your project files:** In this project the key files are `voice_chatbot.py`, `requirements.txt` and this report (`chatbot_project_report.md`).  You may also include MP3 files (`happy_birthday.mp3`, `sample_song.mp3`) and example notebooks.  If you plan to share your PictoBlox project file (`Smart AI Chatbot.zip` from STEMpedia’s project page) you can upload it as well【364386203969537†L310-L313】.
3. **Commit and push:** Use Git on your local machine or in a terminal.  Typical commands are:

   ```sh
   git init
   git add .
   git commit -m "Initial commit of voice‑activated chatbot project"
   git branch -M main
   git remote add origin https://github.com/yourusername/voice-chatbot.git
   git push -u origin main
   ```

4. **Publish a Colab notebook (optional):** To make it easy for others to run your chatbot in the cloud, create a Jupyter notebook with code from `voice_chatbot.py` and upload it to your repository.  Then share a link in the README such as `https://colab.research.google.com/github/yourusername/voice-chatbot/blob/main/voice_chatbot.ipynb`.
5. **Keep API keys secret:** Never commit your OpenAI API key or any other secrets to a public repository.  In the Python script the `main()` function’s default parameter is `None`; instruct users to supply their own keys locally.

## Conclusion

The PictoBlox Speech Recognition extension provides a beginner‑friendly way to create voice‑interactive chatbots.  By following STEMpedia’s guide you can build a project that greets users, recognises their questions, responds using pre‑programmed answers and celebrates events like birthdays with music and graphics【364386203969537†L248-L269】.  For more advanced functionality you can transition to Python using the provided script, enabling ChatGPT integration and custom commands.  Whether you choose PictoBlox or Python, this project helps you explore key artificial‑intelligence concepts like speech recognition, natural‑language processing and human–computer interaction.