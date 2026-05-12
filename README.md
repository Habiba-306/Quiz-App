# 🧠 Python Interactive Quiz Application

A lightweight, interactive Python Quiz Application built to test core programming concepts. This project features a native desktop GUI using **Tkinter** and includes data dependencies for web expansions using **Streamlit**.

---

## ✨ Features

* **Interactive Gameplay:** Questions load dynamically with multiple-choice options.
* **Instant Scoring:** Tracks user progress and increments scores upon correct selections.
* **Comprehensive Summary:** Generates a post-quiz popup detailing the final score alongside correct answers for any missed questions.
* **Dual-Interface Ready:** Runs natively as a desktop app while supporting advanced computer vision and web UI requirements.

---

## 🛠️ Prerequisites & Installation

Ensure you have **Python 3.8+** installed on your machine.

### 1. Clone the Repository

```bash
git clone https://github.com/Habiba-306/Quiz-App.git
cd Quiz-App

```

### 2. Install Dependencies

Install the required packages listed in your configuration:

```bash
pip install -r requirements.txt

```

#### **`requirements.txt`**

```text
torch
torchvision
opencv-python
numpy
streamlit
Pillow

```

*(Note: `tkinter` is included directly inside Python's standard library).*

---

## 🚀 Usage

To launch the native desktop GUI version of the quiz app, simply execute your main script:

```bash
python main.py

```

*(If your file is named differently, replace `main.py` with your exact file name).*

---

## 🎮 How It Works

1. **Answer Questions:** Click the button corresponding to your choice (A, B, C, or D).
2. **Progress:** The app automatically advances to the next question upon selection.
3. **Review:** Once finished, a confirmation window alerts you of your total score and breaks down exactly which questions were answered incorrectly.

---

## 📝 License

This project is open-source and available under the **MIT License**.
