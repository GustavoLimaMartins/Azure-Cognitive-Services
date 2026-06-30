import os
from get_secret import VariablesManagement
from azure.cognitiveservices.speech import SpeechConfig, SpeechRecognizer, AudioConfig

secrets = VariablesManagement()
speech_config = SpeechConfig(subscription=secrets.KEY, region=secrets.REGION)
speech_config.speech_recognition_language = "pt-BR"

script_dir = os.path.dirname(os.path.abspath(__file__))
audio_path = os.path.join(script_dir, "audio/Gravando.wav")
audio_config = AudioConfig(filename=audio_path)

speech_recognizer = SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)

def recognize_speech():
    print("Recognizing speech from audio file...")
    result = speech_recognizer.recognize_once()
    
    if result.reason == result.reason.RecognizedSpeech:
        print("Recognized: {}".format(result.text))
    elif result.reason == result.reason.NoMatch:
        print("No speech could be recognized: {}".format(result.no_match_details))
    elif result.reason == result.reason.Canceled:
        cancellation_details = result.cancellation_details
        print("Speech Recognition canceled: {}".format(cancellation_details.reason))
        if cancellation_details.reason == cancellation_details.reason.Error:
            print("Error details: {}".format(cancellation_details.error_details))

if __name__ == "__main__":
    recognize_speech()
