import requests

# Rewrite text with dummy function (keep simple)
def rewrite_text_with_tone(original_text, tone):
    tone_prefix = {
        "Neutral": "[Neutral tone] ",
        "Suspenseful": "[Suspenseful tone] ",
        "Inspiring": "[Inspiring tone] "
    }
    return f"{tone_prefix.get(tone, '')}{original_text}"

# Text-to-speech using ElevenLabs API
def text_to_speech(text):
    API_KEY = ''  # Replace with your ElevenLabs API key
    url = ""
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'text': text,
        'voice_settings': {
            'stability': 0.5,
            'similarity_boost': 0.5
        }
    }

    response = requests.post(url, json=data, headers=headers)
    if response.status_code == 200:
        return response.content
    else:
        error_message = f"TTS API Error: {response.status_code} - {response.text}"
        print(error_message)  # Log the error for debugging
        raise Exception(error_message)
