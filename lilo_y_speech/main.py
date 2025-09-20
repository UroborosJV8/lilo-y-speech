import speech_recognition as sr
import pyaudio

def speech_to_text(language):
    recognizer = sr.Recognizer()

    #usa microfono
    with sr.Microphone() as source:
        print('ajustando sonido ambiental...')
        recognizer.adjust_for_ambient_noise(source)
        print("escuchando...")
        

        try:
            audio = recognizer.listen(source)
            text = recognizer.recognize_google(audio, language=language)
            with open ('speech.txt',"a") as file:
                file.write(f"{text}\n")
                
            return text
        except:
            return "no se puede reconocer el audio"
        
speech_to_text("es-ES")