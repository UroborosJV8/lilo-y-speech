import speech_recognition as speech_recog
#### V1 - función


def speech():
    recog = speech_recog.Recognizer()

    try:
        with speech_recog.Microphone() as audio_file:
            print("🎤 Escuchando... (habla ahora)")
            recog.adjust_for_ambient_noise(audio_file)
            audio = recog.listen(audio_file)
            print("🧠 Reconociendo...")

            text = recog.recognize_google(audio, language="es-ES")
            print("✅ Texto reconocido:", text)
            # Guardar en un archivo de texto
            with open("voz_a_texto.txt", "a", encoding="utf-8") as archivo:
                archivo.write(text + "\n")

            return text
            

    except Exception as error:
        print("⚠️ Ocurrió un error:", error)
        return None

    
speech()