import time
from wifi_comm import WiFiHandler

def test_thingspeak():
    print("Testing ThingSpeak Connection...")
    wifi = WiFiHandler()
    
    print("Sending '1' (Crack Detected)...")
    wifi.send_command(1, 0.98)
    
    print("Waiting 20 seconds (ThingSpeak rate limit)...")
    time.sleep(20)
    
    print("Sending '0' (Normal)...")
    wifi.send_command(0, 0.95)
    
    print("\nTest Complete. Check ThingSpeak Channel 3233108 manually to confirm updates.")

if __name__ == "__main__":
    test_thingspeak()
