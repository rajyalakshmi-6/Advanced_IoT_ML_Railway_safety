from django.shortcuts import render
from django.http import StreamingHttpResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .camera import VideoCamera
import cv2
import numpy as np

def index(request):
    return render(request, 'core/index.html')

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')

def video_feed(request):
    return StreamingHttpResponse(gen(VideoCamera()),
                                 content_type='multipart/x-mixed-replace; boundary=frame')

@csrf_exempt
def upload_image(request):
    if request.method == 'POST' and request.FILES.get('image'):
        image_file = request.FILES['image']
        
        # Read image to memory
        file_bytes = np.frombuffer(image_file.read(), np.uint8)
        frame = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
        
        # Use the detector from the Camera singleton (to reuse loaded model)
        camera = VideoCamera() 
        is_crack, confidence, processed_frame = camera.detector.detect_crack(frame)
        
        # Sync with ThingSpeak
        camera.wifi.send_command(1 if is_crack else 0, confidence)
        
        # Encode result image to base64 to display in HTML
        _, buffer = cv2.imencode('.jpg', processed_frame)
        import base64
        img_str = base64.b64encode(buffer).decode()
        
        context = {
            'result_image': img_str,
            'is_crack': is_crack,
            'confidence': confidence,
            'status': "CRACK DETECTED" if is_crack else "Normal Track"
        }
        return render(request, 'core/index.html', context)
        
    return render(request, 'core/index.html')
