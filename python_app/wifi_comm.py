import requests
import threading
import time

# ThingSpeak Config
API_KEY = "MMYT56K2W6SORBCU"
THINGSPEAK_URL = "https://api.thingspeak.com/update"

class WiFiHandler:
    def __init__(self, ip_address=None):
        print(f"Cloud Link Handler Initialized (ThingSpeak).")
        self.last_state = -1 
        self.last_send_time = 0
        self.SEND_COOLDOWN = 15.5 # Seconds (ThingSpeak needs ~15s delay)

    def _send_thingspeak(self, value, confidence=None):
        try:
            print(f"[Thread] Starting ThingSpeak Request... Value={value}")
            params = {'api_key': API_KEY, 'field1': value}
            if confidence is not None:
                params['field2'] = f"{confidence:.2f}"
            
            r = requests.get(THINGSPEAK_URL, params=params, timeout=10)
            
            print(f"Sent ThingSpeak: Status={value}, Conf={confidence} | Code={r.status_code}")
            if r.status_code != 200:
                 print(f"[Thread] Error Body: {r.text}")

        except Exception as e:
            print(f"[Thread] ThingSpeak Exception: {e}")
            import traceback
            traceback.print_exc()

    def send_command(self, command, confidence=None):
        """
        Sends data to ThingSpeak.
        command: 1 (Crack) or 0 (Normal)
        confidence: float (0.0 to 1.0)
        """
        current_time = time.time()
        time_since_last = current_time - self.last_send_time
        
        # ThingSpeak has a ~15 second rate limit. 
        if time_since_last > self.SEND_COOLDOWN:
            print(f"\n[ThingSpeak] ACTION: Sending Data (Status={command}, Conf={confidence or 0.0})")
            print(f"[ThingSpeak] Seconds since last update: {time_since_last:.1f}s")
            
            try:
                t = threading.Thread(target=self._send_thingspeak, args=(command, confidence))
                t.daemon = True 
                t.start()
                print(f"[ThingSpeak] INFO: Thread started successfully.")
                self.last_state = command
                self.last_send_time = current_time
            except Exception as e:
                print(f"[ThingSpeak] ERROR: Failed to start communication thread: {e}")
        else:
            # Inform user about the rate limit
            if int(current_time) % 5 == 0:
                print(f"[ThingSpeak] WAIT: Rate limit active. {self.SEND_COOLDOWN - time_since_last:.1f}s remaining.")
