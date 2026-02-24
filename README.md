# 🖐️ Hand Gesture Detection - Finger Counter

A real-time hand gesture detection project using Python, OpenCV, and MediaPipe. It detects hands through a webcam, counts the number of fingers raised, and identifies whether the hand is left or right.

---

## 📸 Features

- ✅ Real-time hand detection using webcam
- ✅ Counts fingers raised (0 to 5)
- ✅ Detects left hand and right hand separately
- ✅ Supports up to 2 hands simultaneously
- ✅ Displays hand landmarks visually on screen

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Programming Language |
| OpenCV (`cv2`) | Webcam capture and display |
| MediaPipe | Hand landmark detection |
| NumPy | Numerical computations |

---

## ⚙️ Requirements

- Python 3.11 (MediaPipe does NOT support Python 3.13)
- Webcam

---

## 📦 Installation

**Step 1:** Clone this repository
```bash
git clone https://github.com/YourUsername/hand-gesture-detection.git
cd hand-gesture-detection
```

**Step 2:** Install required libraries
```bash
py -3.11 -m pip install opencv-python mediapipe==0.10.9 numpy
```

---

## ▶️ How to Run

Open PowerShell or Command Prompt and run:

```bash
py -3.11 "final finger  gesture count.py"
```

A webcam window will open. Show your hand to the camera and it will detect and count your fingers in real time!

---

## 🎮 Controls

| Key | Action |
|-----|--------|
| `Q` | Quit the application |

---

## 📁 Project Files

| File | Description |
|------|-------------|
| `final finger  gesture count.py` | Main project file with handedness detection |
| `finger_counter.py` | Alternative finger counter version |
| `fingerdeep.py` | Extended version of the project |

---

## 🔍 How It Works

1. Webcam captures live video frames
2. Each frame is converted from BGR to RGB
3. MediaPipe processes the frame and detects hand landmarks (21 points per hand)
4. The code checks each finger's tip position vs its base joint position
5. If the tip is above the base → finger is **up** ✅
6. Thumb uses X-axis comparison (left/right) instead of Y-axis
7. Total count is displayed on screen in real time

---

## ⚠️ Common Issues & Fixes

| Error | Fix |
|-------|-----|
| `No module named 'cv2'` | Run `py -3.11 -m pip install opencv-python` |
| `module 'mediapipe' has no attribute 'solutions'` | Run `py -3.11 -m pip install mediapipe==0.10.9` |
| MediaPipe won't install | Make sure you are using Python 3.11, not 3.13 |

---

## 👩‍💻 Author

**Prachi**
SEM-02 DIV C — Python Lab Project

---

## 📄 License

This project is for educational purposes.
