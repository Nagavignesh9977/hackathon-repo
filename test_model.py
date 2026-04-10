import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image
import os

model = tf.keras.models.load_model("accident_model.h5")

folder = "test_image"

for file in os.listdir(folder):
    path = os.path.join(folder, file)
    
    img = image.load_img(path, target_size=(224,224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0
    
    prediction = model.predict(img_array)
    
    if prediction[0][0] > 0.5:
        print(f"{file} → 🚨 Accident Detected")
    else:
        print(f"{file} → ✅ No Accident")