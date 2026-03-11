# Unity_ai_socket

AI Gesture Recognition → Unity (Socket Communication)
A simple demo showing how AI-based gesture recognition from a webcam can control or communicate with Unity in real time using TCP sockets.
This project demonstrates how a Python AI program can interact with a Unity application by sending recognized gestures through a socket connection.
The Unity side receives the gesture and reacts to it (e.g., printing text or triggering object actions).
Project Overview
The system contains two components:
Python AI Server
Captures webcam frames
Detects hand gestures using MediaPipe
Classifies gestures
Sends the detected gesture to Unity through a TCP socket
Unity Client
Connects to the Python server
Receives gesture messages
Prints or reacts to the gesture in the Unity scene

Requirements:
Python
Python 3.8+
Install dependencies:
pip install opencv-python mediapipe

Project structure:
AI-Gesture-Unity-Socket-Demo
│
├── python
│   └── gesture_server.py
│
├── unity
│   └── GestureClient.cs
│
└── README.md

System Architecture:

Webcam

   ↓
   
Python AI Gesture Recognition

   ↓
   
TCP Socket Communication

   ↓
   
Unity Client

   ↓
   
Game Object Reaction / Console Output

How to run:
Step 1 — Start the Python Server
python gesture_server.py
 then you should see:
Waiting for Unity client...

Step 2 — Run Unity
Open the Unity project
Add the script GestureClient.cs to a GameObject
Press Play
Unity will connect to the Python server automatically.


Example Output:
Python console:
Waiting for Unity client...
Connected to: ('127.0.0.1', 53422)
Sent: OPEN_HAND
Sent: FIST
Sent: PEACE

Unity console:
Connected to Python server
Gesture: OPEN_HAND
Gesture: FIST
Gesture: PEACE

Features:
Real-time AI hand gesture detection
Socket communication between Python and Unity
Simple and lightweight demo
Easy to extend for interactive games or AR/VR systems
Supported Gestures (Demo)
Gesture	Description
OPEN_HAND	Default hand pose
FIST	Closed hand
PEACE	Two fingers gesture
These gestures are classified using simple rules based on hand landmarks detected by MediaPipe.


Reference material:
a github project which is an example of socket communication:
https://github.com/Siliconifier/Python-Unity-Socket-Communication 
a research paper of implementing AI in development process: https://www.theseus.fi/bitstream/handle/10024/496604/Breugelmans_Arno.pdf?sequence=2
