import os
from get_secret import VariablesManagement
from azure.cognitiveservices.speech import AudioConfig
from azure.cognitiveservices.speech.translation import TranslationRecognizer, SpeechTranslationConfig

secrets = VariablesManagement()
speech_config = SpeechTranslationConfig(subscription=secrets.KEY, region=secrets.REGION)
speech_config.speech_recognition_language = "pt-BR"
speech_config.add_target_language("fr")

script_dir = os.path.dirname(os.path.abspath(__file__))
audio_path = os.path.join(script_dir, "audio/Gravando.wav")
audio_config = AudioConfig(filename=audio_path)

translator = TranslationRecognizer(translation_config=speech_config, audio_config=audio_config)

def translate_speech():
    print("Translating speech...")
    result = translator.recognize_once()
    if result.reason == result.reason.TranslatedSpeech:
        print(f"Translated speech: {result.translations}")
    elif result.reason == result.reason.Canceled:
        cancellation_details = result.cancellation_details
        print(f"Translation canceled: {cancellation_details.reason}")
        if cancellation_details.reason == cancellation_details.reason.Error:
            print(f"Error details: {cancellation_details.error_details}")

if __name__ == "__main__":
    translate_speech()
