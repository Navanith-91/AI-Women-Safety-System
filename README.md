# 🛡️ AI-Based Women Safety System

An AI-powered real-time women safety application that detects distress voice patterns using Machine Learning and automatically triggers emergency alerts with location details.

---

## 📌 Overview

The AI-Based Women Safety System is designed to enhance personal safety by continuously monitoring audio input through the device microphone. When distress or panic voice patterns are detected, the system automatically sends emergency alerts and logs incidents for future analysis.

This project combines:
- Machine Learning
- Audio Signal Processing
- Real-Time Monitoring
- Web Integration
- Incident Logging

to create a practical real-world safety solution.

---

## 🚀 Features

✅ Real-time distress voice detection  
✅ Continuous microphone monitoring  
✅ Automatic emergency email alerts  
✅ Google Maps location sharing  
✅ Manual SOS button using Flask web app  
✅ Incident logging using SQLite database  
✅ Desktop deployment support using PyInstaller  
✅ Real-world deployable architecture  

---

## 🧠 Machine Learning Workflow

1. Audio dataset collection  
2. MFCC feature extraction using Librosa  
3. Feature scaling and preprocessing  
4. Model training using Scikit-learn  
5. Real-time audio prediction  
6. Emergency alert triggering  

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core development |
| Scikit-learn | Machine Learning |
| Librosa | Audio feature extraction |
| NumPy | Numerical processing |
| Flask | Web application |
| SQLite | Incident logging |
| HTML/CSS | Frontend UI |
| PyInstaller | Desktop deployment |

---

## 📂 Project Structure

```bash
Women_saftey_ai/
│
├── backend/
│   ├── app.py
│   ├── alert.py
│   ├── database.py
│   ├── location.py
│
├── frontend/
│   ├── index.html
│
├── utils/
│   ├── realtime_detection.py
│   ├── train_model.py
│
├── model/
│
├── README.md
├── requirements.txt
└── main.py
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Women-Safety-System.git
```

### 2️⃣ Navigate to Project Folder

```bash
cd AI-Women-Safety-System
```

### 3️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 4️⃣ Activate Virtual Environment

#### Windows
```bash
venv\Scripts\activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Run Web Application

```bash
cd backend
python app.py
```

### Run Real-Time Detection

```bash
cd utils
python realtime_detection.py
```

---

## 📧 Emergency Alert System

When distress is detected:
- Email alert is automatically sent
- Location link is attached
- Incident is logged into database

---

## 🗂️ Incident Logging

All emergency events are stored with:
- Timestamp
- Alert type
- Location details

using SQLite database.

---

## 🌍 Real-World Deployment

The system is deployable as a desktop application using PyInstaller.

This hybrid architecture allows:
- Real-time microphone access locally
- Reliable alert generation
- Real-world usability

---

## 🔮 Future Enhancements

- Mobile application integration
- GPS-based exact location tracking
- Deep learning model improvements
- Cloud-based dashboard
- SMS and push notification support

---

## 👨‍💻 Author

**Navanith V**

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
