import cv2
import tensorflow as tf
import numpy as np

# Load trained model
model = tf.keras.models.load_model("accident_model.h5")

# Load video
cap = cv2.VideoCapture("accident_vedio2.mp4")

if not cap.isOpened():
    print("❌ Video not opened")
    exit()
else:
    print("✅ Video opened successfully")

cv2.namedWindow("Video Detection", cv2.WINDOW_NORMAL)

# 🔥 PARAMETERS (tuned for your model)
THRESHOLD = 0.25
CONFIRM_FRAMES = 3

# 🔥 CONTROL VARIABLES
accident_count = 0
alert_sent = False

while cap.isOpened():
    ret, frame = cap.read()
    
    if not ret:
        print("❌ No frames received")
        break

    # Preprocess frame
    img = cv2.resize(frame, (224, 224))
    img_array = np.expand_dims(img, axis=0) / 255.0

    # Prediction
    prediction = model.predict(img_array)
    conf = prediction[0][0]

    print("confidence:", conf)

    # 🔥 MAIN LOGIC
    if not alert_sent:
        if conf < THRESHOLD:
            accident_count += 1
        else:
            accident_count = max(0, accident_count - 1)

        if accident_count <= CONFIRM_FRAMES:
            label = "🚨 ACCIDENT CONFIRMED"
            color = (0, 0, 255)

            print("🚨 FINAL ALERT SENT!")

            alert_sent = True   # 🔥 stop forever
        else:
            label = "No Accident"
            color = (0, 255, 0)

    else:
        # After detection → never trigger again
        label = "🚨 Accident Already Detected"
        color = (0, 0, 255)

    # Display result
    cv2.putText(frame, label, (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    cv2.imshow("Video Detection", frame)

    if cv2.waitKey(50) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()