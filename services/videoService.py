import uuid
import requests
import os

PEXELS_API_KEY = os.environ.get('PEXELS_API_KEY', 'YOUR_PEXELS_API_KEY')

def fetch_media(topic):
    headers = {"Authorization": PEXELS_API_KEY}
    try:
        res = requests.get(f"https://api.pexels.com/v1/search?query={topic}&per_page=5", headers=headers, timeout=10)
        data = res.json()
        images = [photo['src']['medium'] for photo in data.get('photos', [])]
    except Exception:
        images = []
    return images

def generateVideo(script, language):
    voice_map = {
        'am': 'amharic_voice', 'om': 'oromo_voice', 'ti': 'tigrinya_voice',
        'so': 'somali_voice', 'sid': 'sidamo_voice', 'gr': 'gurage_voice',
        'aa': 'afar_voice', 'ha': 'hadiyya_voice', 'ga': 'gamo_voice', 'en': 'english_voice'
    }
    voice = voice_map.get(language, 'english_voice')
    topic = (script or 'default').split()[0]
    media_list = fetch_media(topic)
    video_filename = f"{uuid.uuid4()}.mp4"
    # TODO: integrate cloud AI video generator (OpenAI/Runway/etc.)
    # This MVP returns a placeholder URL; update to your storage URL after integrating.
    video_url = f"https://your-cloud-storage.com/{video_filename}"
    return {"video_url": video_url, "media_list": media_list}
