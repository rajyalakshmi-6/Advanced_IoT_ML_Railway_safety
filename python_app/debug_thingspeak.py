import requests

def check_thingspeak():
    channel_id = "3233103"
    
    # Check Field 1 (Status)
    url1 = f"http://api.thingspeak.com/channels/{channel_id}/fields/1/last.txt"
    try:
        r1 = requests.get(url1)
        print(f"Field 1 Raw: {repr(r1.text)}")
    except Exception as e:
        print(f"Field 1 Error: {e}")

    # Check Field 2 (Confidence)
    url2 = f"http://api.thingspeak.com/channels/{channel_id}/fields/2/last.txt"
    try:
        r2 = requests.get(url2)
        print(f"Field 2 Raw: {repr(r2.text)}")
    except Exception as e:
        print(f"Field 2 Error: {e}")

if __name__ == "__main__":
    check_thingspeak()
