import speech_recognition as sr
import pyttsx3
from googletrans import Translator
from colorama import init,Fore
init(autoreset=True)
print(f'{Fore.YELLOW}TRANSLATOR...ENGLISH and HINDI')
def get_voice_id(engine, lang_code):
    voices = engine.getProperty('voices')
    for voice in voices:
        langs = [
            lang.decode('utf-8').lower()
            if isinstance(lang, bytes) else lang.lower()
            for lang in getattr(voice, 'languages', [])
        ]
        if lang_code in voice.id.lower() or any(lang_code in lang for lang in langs):
            return voice.id
    return engine.getProperty('voice')

def speak(text, lang_code):
    engine = pyttsx3.init()
    engine.setProperty('rate', 140)
    engine.setProperty('voice', get_voice_id(engine, lang_code))
    engine.say(text)
    engine.runAndWait()

def listen(language_code):
    recogniser = sr.Recognizer()
    with sr.Microphone() as source:
        print(f'{Fore.BLUE}Speak now ({language_code})...')
        recogniser.adjust_for_ambient_noise(source, duration=0.7)
        audio = recogniser.listen(source)
    return recogniser.recognize_google(audio, language=language_code)

def translate(text, dest_language):
    translator = Translator()
    return translator.translate(text, dest=dest_language).text


def run_session():
    try:
        english_text = listen('en-US')
    except sr.UnknownValueError:
        print(f'{Fore.RED}Could not understand English input.')
        return
    except sr.RequestError as e:
        print(f'{Fore.RED}English speech API error: {e}')
        return

    hindi_text = translate(english_text, 'hi')
    print(f'{Fore.CYAN}You said (English): {english_text}')
    print(f'{Fore.MAGENTA}Translated to hindi: {hindi_text}')
    speak(hindi_text, 'hi')

    try:
        hindi_reply = listen('hi-IN')
    except sr.UnknownValueError:
        print(f'{Fore.RED}Could not understand Hindi reply.')
        return
    except sr.RequestError as e:
        print(f'{Fore.RED}Hindi speech API error: {e}')
        return

    english_reply = translate(hindi_reply, 'en')
    print(f'{Fore.GREEN}Hindi reply: {hindi_reply}')
    print(f'{Fore.MAGENTA}Translated back to English: {english_reply}')
    speak(english_reply, 'en')

def main():
    while True:
        run_session()
        if input(f'{Fore.BLUE}Press anything else to stop, or ENTER to translate another exchange: ') != '':
            break
if __name__=='__main__':
    main()
