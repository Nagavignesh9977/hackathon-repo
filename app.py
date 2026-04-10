from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import tensorflow as tf
import numpy as np
import requests
import smtplib
from email.mime.text import MIMEText
import threading
import winsound

# ==============================
# 🌐 APP SETUP
# ==============================
app = Flask(__name__)
CORS(app)

# ==============================
# 🔐 EMAIL CONFIG
# ==============================
SENDER_EMAIL = "anumulanagavignesh@gmail.com"
APP_PASSWORD = "aarksmrhmxwunplz"

# ==============================
# 📱 SMS CONFIG
# ==============================
FAST2SMS_API_KEY = "YKftnX3Wi4TAy0o1QSlwCZ2qrgBUJ78EcazOkvIPFeG6xjsHRmLpPXMCHuzIiQ7Jg4vjNmAcKSR8Uo92"  # 🔴 change this

# ==============================
# 🤖 LOAD MODEL
# ==============================
model = tf.keras.models.load_model("accident_model.h5")

# ==============================
# 📧 EMAIL FUNCTION
# ==============================
def send_email(message, receivers):
    msg = MIMEText(message)
    msg["Subject"] = "🚨 Accident Alert"
    msg["From"] = SENDER_EMAIL
    msg["To"] = ", ".join(receivers)

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(SENDER_EMAIL, APP_PASSWORD)
    server.sendmail(SENDER_EMAIL, receivers, msg.as_string())
    server.quit()

    print("✅ Email sent")


# ==============================
# 📱 SMS FUNCTION
# ==============================
def send_sms(message, numbers):
    url = "https://www.fast2sms.com/dev/bulkV2"

    payload = {
        "route": "q",
        "message": message,
        "language": "english",
        "flash": 0,
        "numbers": ",".join(numbers)
    }

    headers = {
        "authorization": FAST2SMS_API_KEY,
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    print("📱 SMS:", response.text)


# ==============================
# 🏥 GET NEAREST HOSPITAL
# ==============================
def get_nearby_hospital(lat, lon):
    try:
        url = "https://nominatim.openstreetmap.org/search"

        params = {
            "q": "hospital",
            "format": "json",
            "limit": 1,
            "lat": lat,
            "lon": lon
        }

        headers = {
            "User-Agent": "accident-app"
        }

        res = requests.get(url, params=params, headers=headers).json()

        if res:
            name = res[0]["display_name"]
            h_lat = res[0]["lat"]
            h_lon = res[0]["lon"]

            link = f"https://maps.google.com/?q={h_lat},{h_lon}"

            return name, link

    except Exception as e:
        print("Hospital Error:", e)

    # ✅ FIXED LINE
    return "Nearby hospital not found", f"https://maps.google.com/?q={lat},{lon}"
# ==============================
# 🚨 DETECTION FUNCTION
# ==============================
def detect_accident(user_data):

    cap = cv2.VideoCapture("accident_video.mp4")

    counter = 0
    THRESHOLD = 0.30

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        img = cv2.resize(frame, (224, 224))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img = np.expand_dims(img, axis=0) / 255.0

        pred = model.predict(img, verbose=0)
        conf = pred[0][0]

        print("Confidence:", conf)

        # 🔥 IMPORTANT FIX
        if conf > THRESHOLD:
            counter += 1
        else:
            counter = 0

        if counter >= 5:
            print("🚨 ACCIDENT DETECTED!")

            lat = user_data["lat"]
            lon = user_data["lon"]

            location_link = f"https://maps.google.com/?q={lat},{lon}"

            hospital_name, hospital_link = get_nearby_hospital(lat, lon)
            hospital_name, hospital_link = get_nearby_hospital(lat, lon)

# 🔥 ADD HERE
            print("Hospital:", hospital_name)
            print("Hospital Link:", hospital_link)
            # 👨‍👩‍👧 GUARDIAN MESSAGE
            guardian_msg = f"""
🚨 ACCIDENT ALERT 🚨

👤 Victim: {user_data['name']}

📍 Live Location:
{location_link}

🏥 Nearest Hospital:
{hospital_name}
{hospital_link}

⚠ Immediate help required!
"""

            # 🏥 HOSPITAL MESSAGE
            hospital_msg = f"""
🚑 EMERGENCY CASE 🚑

👤 Victim: {user_data['name']}
🩺 Health: {user_data['health']}

📍 Accident Location:
{location_link}

⚠ Patient requires urgent attention!
"""

            # 📱 SMS → Guardians
            send_sms(guardian_msg, user_data["guardians"])

            # 📧 Email → Guardian
            send_email(guardian_msg, ["guardian_email@gmail.com"])

            # 📧 Email → Hospital
            send_email(hospital_msg, ["hospital_email@gmail.com"])

            winsound.Beep(1000, 1000)
            break

    cap.release()


# ==============================
# 🌐 API ROUTE
# ==============================
@app.route('/start', methods=['POST'])
def start():
    data = request.json

    user_data = {
        "name": data["name"],
        "health": data["health"],
        "guardians": data["guardians"],
        "lat": data["lat"],
        "lon": data["lon"]
    }

    thread = threading.Thread(target=detect_accident, args=(user_data,))
    thread.start()

    return jsonify({"status": "Monitoring started"})


# ==============================
# 🚀 RUN SERVER
# ==============================
if __name__ == "__main__":
    app.run(debug=True)