import requests

def test_write():
    API_KEY = "521X0GD8JF9HCETR"
    THINGSPEAK_URL = "https://api.thingspeak.com/update"
    
    # Try writing a test value
    params = {'api_key': API_KEY, 'field1': '0', 'field2': '0.99'}
    
    print(f"Attempting to write to ThingSpeak...")
    try:
        response = requests.get(THINGSPEAK_URL, params=params, timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response Body: {response.text}")
        
        if response.status_code == 200 and response.text != "0":
            print("SUCCESS: Write accepted by ThingSpeak.")
        else:
            print("FAILURE: ThingSpeak did not accept the data (0 usually means error/rate limit).")
            
    except Exception as e:
        print(f"EXCEPTION: {e}")

if __name__ == "__main__":
    test_write()
