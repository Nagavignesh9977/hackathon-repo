# 🚨 ResQ AI - Smart Emergency Response System

ResQ AI is an intelligent accident detection and emergency alert system that automatically detects accidents and notifies guardians, hospitals, and police with real-time location and medical data.

---

## 🚀 Features

- 🤖 AI-based accident detection using deep learning
- 📍 Real-time location tracking
- 🏥 Nearest hospital detection
- 🚓 Nearby police station identification
- 📧 Automated email alerts
- 📄 Medical report (PDF) sharing with hospitals
- 🎤 Voice-based emergency backup system
- 🌐 Web-based user interface

---

## 🧠 System Workflow

1. User enters details and uploads medical report
2. System monitors video input (camera/video)
3. AI model detects accident
4. Location is captured
5. Nearby hospital & police station are identified
6. Alerts are sent:
   - Guardian → basic alert
   - Hospital → detailed alert + PDF
   - Police → incident report

---

## 📁 Project Structure
ImageDetection/
│
├── app.py # Main backend (Flask + AI + Alerts)
├── index.html # Frontend UI
├── ResQ_Voice.py # Voice emergency system
├── accident_model.h5 # Trained AI model
├── hospitals.json # Hospital database
├── uploads/ # Uploaded medical reports
├── dataset/ # Training dataset
├── train_model.py # Model training
├── test_model.py # Model testing
├── live_detection.py # Camera-based detection
└── other utility scripts

---

## ⚙️ Main Module: `app.py`

This is the core of the system. It handles:

### 🔹 1. Flask API
- Receives user data from frontend
- Handles file upload (medical PDF)
- Starts accident detection in background thread

### 🔹 2. AI Detection
- Loads trained model (`accident_model.h5`)
- Processes video frames
- Detects accident based on confidence threshold

### 🔹 3. Location Handling
- Uses browser GPS (frontend)
- Generates Google Maps link

### 🔹 4. Nearby Services Detection
- Uses OpenStreetMap (Overpass API)
- Finds:
  - Nearest hospital
  - Nearest police station

### 🔹 5. Alert System (Email-Based)
- 👨‍👩‍👧 Guardian:
  - Receives simple alert (no PDF)
- 🏥 Hospital:
  - Receives detailed message + medical PDF
- 🚓 Police:
  - Receives incident report with hospital location

### 🔹 6. Multithreading
- Detection runs in background
- Keeps API responsive

---

## 🎤 Voice System: `ResQ_Voice.py`

A backup emergency system using voice commands.

### Features:
- Detects keywords like:
  - "help"
  - "accident"
  - "emergency"
- Uses offline speech recognition (Vosk)
- Sends emergency alerts when triggered

👉 Used when:
- User cannot interact manually
- Camera system fails

---

## 🌐 Frontend (`index.html`)

- Simple and responsive UI
- Collects:
  - Name
  - Guardian contacts
  - Medical report (PDF)
- Captures real-time location
- Sends data to backend via API

---

## 🧪 Model Training

- Dataset:
  - Accident
  - No Accident
- Model:
  - CNN-based classifier
- Input size:
  - 224x224 images

---

## 🚀 How to Run

### 1️⃣ Install dependencies
pip install flask tensorflow opencv-python numpy requests

### 2️⃣ Run backend

### 3️⃣ Open frontend

---

## 📌 Important Notes

- Email alerts use Gmail SMTP
- PDF is sent only to hospital
- Uses free APIs (OpenStreetMap)
- SMS removed due to DLT restrictions

---

## 🏆 Highlights

- Real-world emergency system simulation
- Combines AI + Web + Location + Communication
- Focus on reducing response time in accidents

---

## 🎤 Demo Explanation

> "Our system detects accidents using AI and instantly notifies guardians, hospitals, and police with real-time location and medical reports."

---

## 🔮 Future Enhancements

- Live camera integration
- Automatic PDF data extraction (blood group, etc.)
- Database for hospitals and police
- Mobile app version
- Real-time ambulance dispatch

---

## 👨‍💻 Author

ResQ AI Project  
Built as an intelligent emergency response system 🚑
