import requests
import time

API_KEY = "521X0GD8JF9HCETR"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

def test_write():
    print(f"Testing ThingSpeak Write with Key: {API_KEY}")
    params = {'api_key': API_KEY, 'field1': 0, 'field2': 0.55}
    try:
        r = requests.get(THINGSPEAK_URL, params=params, timeout=10)
        print(f"Status Code: {r.status_code}")
        print(f"Response Body: {r.text}")
        if r.text == "0":
            print("FAILED: Response '0' usually means invalid API key or rate limit.")
        elif int(r.text) > 0:
            print(f"SUCCESS: Entry ID {r.text} created.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_write()
