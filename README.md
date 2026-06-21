# Real-Time Image Processing Pipeline using OpenCV

## 📌 Project Description

This project is a real-time image processing application developed using Python and OpenCV. It captures live video from a webcam and processes each frame to generate three different outputs simultaneously:

* Black & White (Grayscale) Image
* Original Camera Feed
* Cartoonized Color Image

The processed images are displayed side by side in a pipeline format, allowing users to compare different image processing techniques in real time.

---

## 🎯 Objective

The objective of this project is to demonstrate real-time image processing techniques using OpenCV and Python by applying multiple filters to live webcam footage.

---

## ✨ Features

* Real-time webcam video capture
* Grayscale image conversion
* Original camera feed display
* Colorful cartoon effect generation
* Parallel image processing pipeline
* Live image processing using OpenCV
* Simple and lightweight implementation

---

## 🛠 Technologies Used

* Python
* OpenCV
* NumPy

---

## 📂 Project Structure

```text
Real-Time-Image-Processing-Pipeline-using-OpenCV/
│
├── civitour.py
└── README.md
```

---

## ▶️ How to Run

1. Install the required libraries:

```bash
pip install opencv-python numpy
```

2. Run the project:

```bash
python cv.py
```

3. Press **Q** to close the application.

---

## 🔄 Processing Pipeline

```
Webcam Input
      ↓
Frame Capture
      ↓
┌─────────────┬─────────────┬─────────────┐
│ Grayscale   │ Original    │ Cartoon     │
└─────────────┴─────────────┴─────────────┘
      ↓
Display Output Window
```

---

## 🚀 Future Enhancements

* Add additional image filters
* Face detection integration
* Edge detection controls
* Save processed images
* Video recording functionality
* GUI controls using Tkinter or PyQt

---

## 📸 Output

The application displays three live image pipelines:

1. Black & White Image
2. Original Camera Feed
3. Cartoonized Color Image

(Add screenshots here if available.)

---

## 👩‍💻 Author

**Komalpreet Kaur**

---

## 📜 License

This project is created for educational and learning purposes.
