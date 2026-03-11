# Unity_ai_socket

work flow:
Webcam
   ↓
Python (MediaPipe gesture detection)
   ↓ TCP socket
Unity (C# client)
   ↓
Console / Game reaction

preset:
pip install opencv-python mediapipe

Create script:
GestureClient.cs
Attach it to a GameObject.


how to test:
python gesture_server.py