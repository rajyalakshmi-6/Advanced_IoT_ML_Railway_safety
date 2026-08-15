import cv2
import threading
import os
import time
from django.conf import settings
from .crack_detection import CrackDetector
from .wifi_comm import WiFiHandler

class VideoCamera(object):
    _instance = None
    
    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(VideoCamera, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def __init__(self):
        if hasattr(self, 'initialized'):
            return
            
        print("Initializing Logic Camera...")
        self.video = cv2.VideoCapture(0)
        
        # Load Model
        base_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(base_dir, 'crack_detection_model.h5')
        self.detector = CrackDetector(model_path=model_path)
        
        # WiFi Comm
        self.wifi = WiFiHandler()
        
        self.initialized = True
        self.last_frame = None
        
    def __del__(self):
        self.video.release()

    def get_frame(self):
        success, image = self.video.read()
        if not success:
            return None
            
        # Run Detection
        is_crack, confidence, processed_frame = self.detector.detect_crack(image)
        
        # Send Alerts (Logic handled inside wifi_comm with throttling)
        if is_crack:
            self.wifi.send_command(1, confidence)
        else:
            self.wifi.send_command(0, confidence)

        # Encode for Streaming
        ret, jpeg = cv2.imencode('.jpg', processed_frame)
        return jpeg.tobytes()
