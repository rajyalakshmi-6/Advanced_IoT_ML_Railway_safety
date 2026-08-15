import cv2
import time
from crack_detection import CrackDetector
from wifi_comm import WiFiHandler

# Configuration
CAMERA_INDEX = 0  # 0 for default webcam, 1 for external

def main():
    print("Initializing System...")
    
    # Initialize Crack Detector
    detector = CrackDetector()
    
    # Initialize Cloud Communication (Telegram)
    wifi = WiFiHandler() # No IP needed
    
    # Initialize Camera
    cap = cv2.VideoCapture(CAMERA_INDEX)
    
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    print("System Ready. Press 'q' to exit.")

    last_alert_time = 0
    alert_interval = 16.0 # Seconds between alerts (ThingSpeak limit is ~15s)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        # Detect Crack
        is_crack, confidence, processed_frame = detector.detect_crack(frame)

        # Handle Alerts
        current_time = time.time()
        if is_crack:
            print(f"CRACK DETECTED! Confidence: {confidence:.2f}")
            wifi.send_command(1, confidence) 
        else:
            print(f"Normal Track (Conf: {confidence:.2f})")
            wifi.send_command(0, confidence)
        
        # Small sleep to prevent flooding CPU/Network too much (20 FPS cap basically)
        # time.sleep(0.05)

        # Display Result using opencv
        cv2.imshow('Railway Monitor', processed_frame)

        # Check for user input
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    # wifi.close() # Not needed for HTTP
    print("System Shutdown.")

if __name__ == "__main__":
    main()
