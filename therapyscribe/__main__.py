import dotenv
import google.generativeai as genai
import os
dotenv.load_dotenv()
import numpy as np
from prompts import diarisation,sysprompt


prompt = "introduce yourselves"


# response = model.generate_content(promptStyle)
# print(response.candidates[0].content.parts[0].text)

class Tokeniser:
    def __init__(self):
        pass

    def tokenise(self, path, interval = 30 ):
        import librosa
        duration = librosa.get_duration(path=path)

        tokens = []
        for i in range(0, np.ceil(duration).astype(int), interval):
            tokens.append((i,min(i+interval, duration)))
        return tokens
class Instance:
    def __init__(self):
        api_key = os.getenv("GEMINI")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-2.5-flash") 
        self.model = model
    
    def generate_content(self, prompt, system_prompt, audio_data=None, raw=False):
        
        content_parts = [
            f"<system>\n{system_prompt}\n</system>",
            f"<prompt>\n{prompt}\n</prompt>"
        ]
        
        if audio_data:
            content_parts.append(audio_data)

        response = self.model.generate_content(contents=content_parts)
        if raw:
            return response
        else:

            if response.candidates and response.candidates[0].content.parts:
                return response.candidates[0].content.parts[0].text
            else:
                return "No transcription available."

        
class Transcriber:
    def __init__(self, instance):
        self.instance = Instance()

    def transcribe(self, path, tokens):
        import librosa
        import soundfile as sf
        from io import BytesIO
        chunkpath = "/Users/adityakinjawadekar/Documents/therapyscribe/backend/therapyscribe/temp"

        y, sr = librosa.load(path)
        responses = []
        try:
            for i in tokens:
                ## ToDo - pad the input signal 
                start = int(i[0]*sr)
                end = int(i[1]*sr)
                print(f"Transcribing {start/sr:.2f}s to {end/sr:.2f}s")
                buffer = BytesIO()
                sf.write(buffer, y[start:end], sr, format='wav')
                buffer.seek(0)
                audio_data = {
                    'mime_type': 'audio/wav',
                    'data': buffer.getvalue()
                }
                prompt = diarisation
                system_prompt = sysprompt
                response = self.instance.generate_content(prompt,system_prompt,audio_data=audio_data)
                print(response)
                print(f"Transcribed {start/sr} to {end/sr} successfully")
                responses.append(response)
        except FileNotFoundError:
            print(f"❌ Error: The file {path} was not found. Please check the file path.")
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")
            return responses

        
# class TherapyScribe:
#     def __init__(self):
#         self.vocal_tokeniser = Tokeniser()
#         self.transcriber = Transcriber()
#         self.report_generator = ReportGenerator()
#         self.memory = Memory()



        
if __name__ == "__main__":
    tokeniser = Tokeniser()
    instance = Instance()
    transcriber = Transcriber(instance)

    tokens = tokeniser.tokenise("/Users/adityakinjawadekar/Documents/therapyscribe/backend/therapyscribe/testSession.mp3")
    # print(tokens)
    responses = transcriber.transcribe("/Users/adityakinjawadekar/Documents/therapyscribe/backend/therapyscribe/testSession.mp3", tokens)

    print(responses)