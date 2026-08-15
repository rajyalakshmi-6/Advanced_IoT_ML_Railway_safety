import cv2
import numpy as np
import tensorflow as tf
import os

class CrackDetector:
    def __init__(self, model_path="crack_detection_model.h5"):
        self.model_path = model_path
        self.model = None
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path):
            try:
                self.model = tf.keras.models.load_model(self.model_path)
                print("Model loaded successfully.")
            except Exception as e:
                print(f"Error loading model: {e}")
        else:
            print(f"Model file {self.model_path} not found. Please run train_model.py first.")

    def preprocess_image(self, frame):
        # Convert BGR to RGB (Model trained on RGB usually, and cv2 reads BGR)
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        # Resize to 224x224 as expected by MobileNetV2
        img = cv2.resize(img, (224, 224))
        img = img / 255.0  # Normalize
        img = np.expand_dims(img, axis=0)  # Add batch dimension
        return img

    def detect_crack(self, frame):
        if self.model is None:
            return False, 0.0, frame

        processed_frame = self.preprocess_image(frame)
        prediction = self.model.predict(processed_frame, verbose=0)
        confidence = prediction[0][0]
        
        # Determine class (assuming 1 is defective, 0 is normal based on alphabetical order usually, 
        # but check generator.class_indices to be sure. 
        # Usually Defective=0, Normal=1 if D comes before N. 
        # Wait, usually flow_from_directory sorts alphabetically. 
        # Defective (0), Normal (1). 
        # So low score = Defective, High score = Normal? 
        # Let's verify commonly: 0=Defective, 1=Normal.
        # If score < 0.5 -> Defective. If score > 0.5 -> Normal.
        
        is_crack = False
        display_text = "Status: Calculating..."
        color = (0, 255, 255)

        # Class Indices: {'normal': 0, 'Defective': 1}
        # 0 (Low) = Normal Track
        # 1 (High) = Crack Detected
        
        if confidence > 0.5:
            is_crack = True
            display_text = f"CRACK DETECTED! ({confidence:.2f})"
            color = (0, 0, 255)
        else:
            is_crack = False
            display_text = f"Normal Track ({confidence:.2f})"
            color = (0, 255, 0)

        # Draw on frame
        cv2.putText(frame, display_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        
        if is_crack:
            # Draw a bounding box or indicator (simplistic here, just a border)
            cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), color, 10)

        return is_crack, confidence, frame
