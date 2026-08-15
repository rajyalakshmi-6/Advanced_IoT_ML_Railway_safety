# Advanced IoT & OpenCV-Based Railway Safety System

This project implements a Railway Safety System using:
- **Python + OpenCV + TensorFlow** for Crack Detection.
- **Arduino Uno** for Sensor Control (IR, Fire, MEMS).
- **NodeMCU (ESP8266)** for IoT Alerts (Telegram/Cloud).

## Project Structure
- `python_app/`: Main application code.
- `arduino_code/`: Firmware for Arduino.
- `nodemcu_code/`: Firmware for NodeMCU.

## Setup Instructions

### 1. Python Environment
1.  Navigate to `python_app`:
    ```bash
    cd python_app
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### 2. Dataset Preparation (Manual Upload) 
You stated you will upload the images yourself. Please place them in the following folders:

1.  **Defective Images:** Copy your 100+ crack/defect images into `python_app/dataset/train/defective/`.
2.  **Normal Images:** Copy your 100+ normal track images into `python_app/dataset/train/normal/`.
3.  **Validation (Optional):** You can put a few images (~20) in `python_app/dataset/val/defective/` and `python_app/dataset/val/normal/`.

**Note:** The training script `train_model.py` requires these specific folder names. Ensure your images are `.jpg`, `.jpeg`, or `.png`.

### 3. Training the Model
Once images are in place, run:
```bash
python train_model.py
```
This will generate `crack_detection_model.h5`.

### 4. Hardware Setup (Cloud Control Mode)
1.  **NodeMCU:** 
    - Upload `iot_notifier.ino` (Update WiFi credentials first).
    - It will automatically connect to Telegram.
2.  **Arduino:** 
    - Upload `railway_controller.ino` (Disconnect 0/1 during upload).
    - Connect **NodeMCU TX** -> **Arduino RX (Pin 0)**.
    - Connect **GND** -> **GND**.

## Troubleshooting
- **Cloud Error:** Ensure PC and NodeMCU both have Internet access.
- **Camera Error:** Check `CAMERA_INDEX` in `main.py`.
- **Model Not Found:** You must run `train_model.py` first.
