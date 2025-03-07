# Gesture-Controlled Car Prototype (Laptop Webcam)

This project is a **gesture-controlled system** that detects hand movements using your **laptop webcam**. The prototype prints **"Follow"** when the palm is up and **"Stop"** when the palm is down. Later, this can be extended to control an **ESP32-based car**.

---

## 📌 Features
- Uses **MediaPipe Hands** to detect hand gestures.
- Detects **palm-up** (Follow) and **palm-down** (Stop).
- Works with **any laptop webcam**.
- Can be extended to send commands to an **ESP32-controlled car**.

---

## 🛠️ Setup Instructions
### 1️⃣ Install Dependencies
Make sure you have **Python 3.8+** installed. Then, install the required libraries:
```bash
pip install opencv-python mediapipe
```

If using **Conda**, create and activate an environment:
```bash
conda create --name gesture_env python=3.8 -y
conda activate gesture_env
pip install opencv-python mediapipe
```

### 2️⃣ Clone or Download the Project
```bash
git clone https://github.com/your-username/GestureControlProject.git
cd GestureControlProject
```

### 3️⃣ Run the Script
```bash
python main.py
```

---

## 🖐️ How It Works
1. The webcam starts detecting your hand.
2. If your **palm is up**, it prints **"Follow"**.
3. If your **palm is down**, it prints **"Stop"**.
4. Press **'q'** to exit.

---

## 🛠️ Future Improvements
✅ Integrate with **ESP32** to control a real car.
✅ Add more gestures for **speed control**.
✅ Implement **Bluetooth/Wi-Fi communication**.

---

## 📝 License
This project is **open-source**. Feel free to modify and improve it!


