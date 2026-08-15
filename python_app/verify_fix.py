import os
import cv2
import numpy as np
from crack_detection import CrackDetector

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NORMAL_IMG = os.path.join(BASE_DIR, "dataset", "train", "normal", "IMG_20201114_100021.jpg")
DEFECTIVE_IMG = os.path.join(BASE_DIR, "dataset", "train", "Defective", "131004959_171473721383413_8222187747086021011_n.jpg")

def test_image(path, label):
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    print(f"\nTesting {label} Image...")
    detector = CrackDetector()
    
    # Read Image
    frame = cv2.imread(path)
    if frame is None:
        print("Failed to read image")
        return

    # Run Detection
    is_crack, confidence, _ = detector.detect_crack(frame)
    
    print(f"file: {os.path.basename(path)}")
    print(f"Confidence (Score>0.5 means Defect): {confidence:.4f}")
    print(f"Result: {'CRACK DETECTED' if is_crack else 'Normal Track'}")
    
    # Validation
    if label == "Normal":
        if not is_crack:
            print("PASS: Correctly identified as Normal")
        else:
            print("FAIL: Incorrectly identified as Crack")
    elif label == "Defective":
        if is_crack:
            print("PASS: Correctly identified as Crack")
        else:
            print("FAIL: Incorrectly identified as Normal")

if __name__ == "__main__":
    with open("verification_result.txt", "w") as f:
        def log(msg):
            print(msg)
            f.write(msg + "\n")
            
        log("Verifying Fix...")
        
        # Test Normal
        path = NORMAL_IMG
        label = "Normal"
        if os.path.exists(path):
            log(f"\nTesting {label} Image...")
            detector = CrackDetector()
            frame = cv2.imread(path)
            is_crack, confidence, _ = detector.detect_crack(frame)
            log(f"file: {os.path.basename(path)}")
            log(f"Confidence (Score>0.5 means Defect): {confidence:.4f}")
            log(f"Result: {'CRACK DETECTED' if is_crack else 'Normal Track'}")
            
            if label == "Normal":
                if not is_crack: log("PASS: Correctly identified as Normal")
                else: log("FAIL: Incorrectly identified as Crack")
        
        # Test Defective
        path = DEFECTIVE_IMG
        label = "Defective"
        if os.path.exists(path):
            log(f"\nTesting {label} Image...")
            # Reuse detector? Or new one. New one is safer for clean state but slower. Reuse is fine.
            frame = cv2.imread(path)
            is_crack, confidence, _ = detector.detect_crack(frame)
            log(f"file: {os.path.basename(path)}")
            log(f"Confidence (Score>0.5 means Defect): {confidence:.4f}")
            log(f"Result: {'CRACK DETECTED' if is_crack else 'Normal Track'}")
            
            if label == "Defective":
                if is_crack: log("PASS: Correctly identified as Crack")
                else: log("FAIL: Incorrectly identified as Normal")
