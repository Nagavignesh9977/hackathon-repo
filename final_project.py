import cv2
import tensorflow as tf
import numpy as np
import smtplib
from email.mime.text import MIMEText
import datetime
import geocoder
import winsound
import time

# ==============================
# 🔐 EMAIL CONFIG (EDIT HERE)
# ==============================
SENDER_EMAIL = "anumulanagavignesh@gmail.com"
RECEIVER_EMAILS = ["bharath2006ch@gmail.com"]
APP_PASSWORD = "aarksmrhmxwunplz"  # no spaces

# ==============================
# 📧 SEND ALERT FUNCTION
# ==============================
def send_alert():

    time_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        g = geocoder.ip('me')
        if g.latlng:
            lat, lon = g.latlng

            location = f"https://maps.google.com/?q={lat},{lon}"
            hospital = f"https://www.google.com/maps/search/hospitals+near+{lat},{lon}"
        else:
            location = "Location unavailable"
            hospital = "Hospital search unavailable"
    except:
        location = "Location unavailable"
        hospital = "Hospital search unavailable"

    message = f"""
🚨 ACCIDENT DETECTED!

🕒 Time: {time_now}

📍 Exact Location:
{location}

🚑 Nearest Hospitals:
{hospital}

⚠ Immediate medical assistance required!

🚑 Please respond immediately.
"""

    msg = MIMEText(message)
    msg["Subject"] = "🚨 Emergency Accident Alert"
    msg["From"] = SENDER_EMAIL
    msg["To"] = ", ".join(RECEIVER_EMAILS)

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, RECEIVER_EMAILS, msg.as_string())
        server.quit()

        print("✅ Email Sent Successfully!")

    except Exception as e:
        print("❌ Email Error:", e)


# ==============================
# 🤖 LOAD MODEL
# ==============================
model = tf.keras.models.load_model("accident_model.h5")

# ==============================
# 🎥 VIDEO INPUT
# ==============================
cap = cv2.VideoCapture("accident_vedio2.mp4")
# cap = cv2.VideoCapture(0)  # for camera

if not cap.isOpened():
    print("❌ Video not working")
    exit()
else:
    print("✅ Video started")

# ==============================
# 🚨 SETTINGS (FINAL TUNED)
# ==============================
THRESHOLD = 0.15
THRESHOLD_FRAMES = 3
ACCIDENT_HOLD = 50
ALERT_COOLDOWN = 30

accident_counter = 0
accident_detected = False
accident_timer = 0
alert_sent = False
last_alert_time = 0

# ==============================
# 🔄 MAIN LOOP
# ==============================
while True:

    ret, frame = cap.read()
    if not ret:
        print("🎬 Video ended")
        break

    # 🔧 Preprocess
    img = cv2.resize(frame, (224, 224))
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_array = np.expand_dims(img, axis=0) / 255.0

    # 🤖 Prediction
    prediction = model.predict(img_array, verbose=0)
    conf = prediction[0][0]

    print("Confidence:", conf)

    # ==============================
    # 🚨 SMART DETECTION LOGIC
    # ==============================
    if conf < THRESHOLD:
        accident_counter += 1
        accident_timer = ACCIDENT_HOLD
    else:
        accident_counter = max(0, accident_counter - 1)

    if accident_counter <= THRESHOLD_FRAMES:
        accident_detected = True

    if accident_timer > 0:
        accident_timer -= 1
        accident_detected = True
    else:
        accident_detected = False
        alert_sent = False

    # ==============================
    # 📧 SEND ALERT (ONLY ONCE)
    # ==============================
    if accident_detected and not alert_sent:
        current_time = time.time()

        if current_time - last_alert_time > ALERT_COOLDOWN:
            print("🚨 Accident Confirmed!")

            winsound.Beep(1000, 1000)
            send_alert()

            last_alert_time = current_time
            alert_sent = True

    # ==============================
    # 🎨 DISPLAY
    # ==============================
    if accident_detected:
        label = "🚨 ACCIDENT DETECTED"
        color = (0, 0, 255)
    else:
        label = "No Accident"
        color = (0, 255, 0)

    cv2.putText(frame, label, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.putText(frame, f"Conf: {conf:.2f}", (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

    cv2.imshow("🚗 Accident Detection System", frame)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

# ==============================
# 🧹 CLEANUP
# ==============================
cap.release()
cv2.destroyAllWindows()