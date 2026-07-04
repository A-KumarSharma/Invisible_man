# 🦸 Invisible Man using YOLOv11 Segmentation

Real-time **Invisible Man** project built with **Python**, **OpenCV**, and **YOLOv11 Instance Segmentation**.

The program captures the background first and then replaces the detected person with the saved background, creating an invisibility cloak effect without requiring a green screen.

---

## 📸 Demo

<img width="537" height="498" alt="image" src="https://github.com/user-attachments/assets/bb8685d2-87dd-4177-a1d3-b7bfdd82a538" />



---

# ✨ Features

* 🚀 Real-time webcam processing
* 🤖 YOLOv11 Instance Segmentation
* 🎭 Invisible person effect
* 📷 Automatic background capture
* ⚡ Fast and lightweight
* 🖥️ Works with any webcam

---

# 📂 Project Structure

```text
Invisible-Man/
│
├── main.py                 # Main application
├── yolo11n-seg.pt          # YOLOv11 segmentation model
├── README.md

```

---

# 🛠 Requirements

* Python 3.10+
* OpenCV
* NumPy
* Ultralytics YOLO

Install dependencies:

```bash
pip install ultralytics opencv-python numpy
```

---

# 📥 Download YOLOv11 Segmentation Model

The model can be downloaded automatically using Ultralytics:

```python
from ultralytics import YOLO

YOLO("yolo11n-seg.pt")
```

or manually from the Ultralytics model repository.

Place the downloaded model in the project folder:

```text
yolo11n-seg.pt
```

---

# ▶️ Run

```bash
python main.py
```

---

# 📖 How it Works

## Step 1

The webcam starts.

## Step 2

Leave the camera view for approximately **3 seconds**.

The program captures a clean background.

## Step 3

Return to the camera.

YOLOv11 detects and segments the person in every frame.

## Step 4

The detected person pixels are replaced with the previously captured background.

The result creates the illusion that the person has become invisible.

---

# 🧠 Algorithm

```text
Start Camera
      │
      ▼
Capture Background
      │
      ▼
Read Webcam Frame
      │
      ▼
YOLOv11 Segmentation
      │
      ▼
Find Person Mask
      │
      ▼
Replace Person Pixels
with Background
      │
      ▼
Display Output
      │
      ▼
Repeat
```

---

# ⌨️ Controls

| Key | Action       |
| --- | ------------ |
| ESC | Exit Program |

---

# 📦 Technologies Used

* Python
* OpenCV
* NumPy
* Ultralytics YOLOv11
* Computer Vision
* Instance Segmentation

---

# ⚙️ Future Improvements

* Multiple person support
* Background re-capture button
* GPU acceleration
* FPS counter
* Video file input
* Save output video
* Custom object invisibility
* Better edge smoothing

---

# 📷 Output

```text
Original Frame
        │
        ▼
YOLO Detects Person
        │
        ▼
Person Mask Created
        │
        ▼
Replace Person with Background
        │
        ▼
Invisible Man Effect
```

---

# 🙏 Acknowledgements

* Ultralytics YOLO
* OpenCV
* NumPy

---

# ⭐ Support

If you found this project useful, consider giving the repository a **⭐ Star**.

It helps others discover the project and motivates further improvements.

Feel free to use, modify, and distribute it for educational or personal projects
