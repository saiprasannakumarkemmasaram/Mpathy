import requests
import json
import time

url = "http://127.0.0.1:8000/api/synthesize"

tests = [
    "This is good.",
    "This is the best news ever I am so happy!!",
    "I am absolutely furious and angry right now!",
    "Are you really sure this is a good idea?",
    "I'm devastated, everything is ruined.",
    "Whoa I didn't expect that at all!"
]

for text in tests:
    print(f"Testing: '{text}'")
    try:
        response = requests.post(url, json={"text": text}, timeout=30) # Allow time for slow network proxy
        if response.status_code == 200:
            data = response.json()
            print(f"  -> Emotion: {data['nlp_analysis']['top_emotion']} (Conf: {data['nlp_analysis']['confidence']:.2f})")
            print(f"  -> Params : {data['tts_parameters']}")
        else:
            print(f"  -> FAILED: {response.text}")
    except Exception as e:
        print(f"  -> Request Failed: {e}")
    print("-" * 40)
    time.sleep(1)
