# Hand Gesture Recognition System

## SkillCraft Technology Machine Learning Internship Project

## Project Overview

This project was developed as part of my **SkillCraft Technology Machine Learning Internship**.

The objective of this project is to build a deep learning-based **Hand Gesture Recognition System** that can classify different hand gestures from images using a **Convolutional Neural Network (CNN)**.

The system processes hand gesture images, extracts important visual features, and predicts the corresponding gesture class.

---

## Features

- Hand gesture image classification
- CNN-based deep learning model
- Image preprocessing and normalization
- Label encoding and dataset preparation
- Model training and evaluation

---

## Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- NumPy
- Scikit-learn
- Matplotlib

---

## Project Structure

```
HandGestureProject/
│
├── main.py
├── leapGestRecog/
│   └── Dataset images
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Dataset

This project uses the **Leap Gesture Recognition Dataset**.

### Dataset Details

- Total Images: 20,000
- Image Size: 64 × 64 pixels
- Image Type: RGB
- Task: Multi-class hand gesture classification

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
cd HandGestureProject
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

For Git Bash:

```bash
source .venv/Scripts/activate
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Activate the virtual environment and run:

```bash
python main.py
```

---

## Model Architecture

The project uses a **Convolutional Neural Network (CNN)** for image classification.

### Input Shape

```
64 × 64 × 3
```

The CNN model learns important image features through convolution layers and performs gesture classification using fully connected layers.

---

## Results

(Add your final training results here)

Example:

```
Training Accuracy: XX%
Validation Accuracy: XX%
```

---

## Learning Outcomes

Through this project, I gained practical experience in:

- Deep Learning model development
- CNN architecture implementation
- Image preprocessing techniques
- TensorFlow and Keras workflow
- Machine Learning project organization

---

## Future Improvements

- Real-time hand gesture recognition using webcam
- Data augmentation for better accuracy
- Model optimization
- Deployment as a web/mobile application

---

## Author

**Sheik Ahmed**