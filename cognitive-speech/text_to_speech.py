import os
from get_secret import VariablesManagement
from azure.cognitiveservices.speech import SpeechConfig, SpeechSynthesizer, AudioConfig

secrets = VariablesManagement()
speech_config = SpeechConfig(subscription=secrets.KEY, region=secrets.REGION)
speech_config.speech_synthesis_language = "pt-BR"
speech_config.speech_synthesis_voice_name = "pt-BR-LeilaNeural"

script_dir = os.path.dirname(os.path.abspath(__file__))
audio_output_path = os.path.join(script_dir, "audio/output.wav")

audio_config = AudioConfig(filename=audio_output_path)
synthesizer = SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)

text_to_speak = "Só tenho uma coisa a dizer: 'Vamos, São Paulo! O maior tricolor do mundo!'."

def text_to_speech(text):
    print(f"Converting text to speech: {text}")
    result = synthesizer.speak_text(text)
    if result.reason == result.reason.SynthesizingAudioCompleted:
        print(f"Audio content written to file: {audio_output_path}")
    elif result.reason == result.reason.Canceled:
        cancellation_details = result.cancellation_details
        print(f"Speech synthesis canceled: {cancellation_details.reason}")
        if cancellation_details.reason == cancellation_details.reason.Error:
            print(f"Error details: {cancellation_details.error_details}")

if __name__ == "__main__":
    text_to_speech(text_to_speak)
