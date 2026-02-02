import speech_recognition as sr
import pyttsx3
from googletrans import Translator

def speak(text,language='en'):
  engine = pyttsx3.init()
  engine.setProperty('rate',150)
  voices = engine.getProperty('voices')

  if language == 'en':
    engine.setProperty('voice',voices[0].id)
  else:
    engine.setProperty('voice',voices[1].id)
  engine.say(text)
  engine.runAndWait()
def speech_to_text():
  recognizer = sr.Recognizer()
  with sr.Microphone() as source:
    print("please speak now in english..")
    audio = recognizer.listen(source)
  try:
        print('Recognizing Speech..')
        text = recognizer.recognize_google(audio,language="en-US")
        print(f"You said :{text}")
        return text
  except sr.UnknownValueError:
        print("Could Not understand the audio")
  except sr.RequestError as e :
        print(f"API Error:{e}")
  return ""
def translate_text(text, target_language='es'):
  translator = Translator()
  translation = translator.translate(text,dest=target_language)
  print(f"Translated Text :{translation.text}")
  return translation.text 

def display_language_options():
    print('Available Language Options:')
    print('1. Arabic (ar)')
    print('2. Urdu (ur)')
    print('3. Hindi (hi)')
    print('4. Spanish (es)')
    print('5. Italian (it)')
    print('6. German (ge)')
    print('7. French (fr)')
    print('8. Tamil (ta)')

    choice = input('Please Select the target number(1-8):')
    language_dict = {
        '1':'ar',
        '2':'ur',
        '3':'hi',
        '4':'es',
        '5':'it',
        '6':'ge',
        '7':'fr',
        '8':'ta'
    }
    return language_dict.get(choice,'es')
def main():
  target_language = display_language_options()
  original_text = speech_to_text()
  if original_text:
    translated_text = translate_text(original_text,target_language=target_language) 
    speak(translated_text, language='en')
    print('Translation spoken out!')
if __name__=='__main__':
  main()

