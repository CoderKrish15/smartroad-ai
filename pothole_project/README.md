![Python](https://img.shields.io/badge/Python-3.10-blue)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-green)
![Flask](https://img.shields.io/badge/Flask-Web%20App-black)
![License](https://img.shields.io/badge/License-MIT-orange)

# 🚧 SmartRoad AI

### AI-Powered Road Infrastructure Analysis and Safety Assessment System

SmartRoad AI is an intelligent road monitoring platform that combines **YOLOv8-based pothole detection**, automated **road condition assessment**, and **infrastructure report generation**.

The system analyzes road images and videos, detects potholes, evaluates road safety conditions, collects road location details, and generates professional maintenance reports with safety recommendations.

Designed for:

- Smart City Initiatives
- Municipal Authorities
- Transportation Departments
- Road Maintenance Agencies

---

## 📌 Problem Statement

Road potholes are one of the leading causes of:

- 🚗 Vehicle Damage
- 🚦 Traffic Congestion
- ⚠️ Road Accidents
- 💰 Increased Maintenance Costs

Traditional road inspections are:

- Manual
- Time-consuming
- Expensive

SmartRoad AI automates the inspection process using **Artificial Intelligence** and **Computer Vision**.

---

## ✨ Features

### 🔍 Intelligent Pothole Detection

- Detect potholes from road images
- Detect potholes from road videos
- YOLOv8-based object detection
- Unique pothole identification
- Accurate localization of damaged regions

### 📊 Automated Road Analysis

- Total pothole count
- Road condition evaluation
- Infrastructure assessment

### 📍 Location-Aware Reporting

Before generating reports, users provide:

- Road Name
- Site Address
- GPS Coordinates (Optional)

### 🚦 Road Risk Assessment

#### 🟢 Safe Zone

Road condition is acceptable with minimal risk.

#### 🟡 Moderate Risk Zone

Road requires monitoring and scheduled maintenance.

#### 🔴 Critical Danger Zone

Immediate repair and intervention required.

### ⚠️ Safety Advisory Engine

#### Cars & Two-Wheelers

- Safe speed recommendations
- Suspension damage warnings
- Tire safety alerts

#### Heavy Vehicles

- Axle damage prevention guidance
- Load-bearing recommendations
- Safe maneuvering guidance

### 📄 Professional Report Generation

Generated reports include:

- Timestamp
- Road location
- Detection image/frame
- Pothole count
- Risk classification
- Safety advisory
- Driving recommendations
- Maintenance recommendations

### 🎥 Multi-Input Support

- Image Analysis
- Video Analysis

### 🌐 Web Application

- Flask-based interface
- Real-time visualization
- Report generation dashboard

---

## 🛠️ Technology Stack

### Programming Language

- Python

### AI & Deep Learning

- YOLOv8
- Ultralytics

### Computer Vision

- OpenCV

### Web Development

- Flask
- HTML5
- CSS3

### Dataset

- Roboflow Pothole Segmentation Dataset

---

## 📂 Project Structure

```text
smartroad-ai/
│
├── app.py
├── detector.py
├── tracker.py
├── train.py
├── requirements.txt
├── README.md
│
├── model/
│   └── best.pt
│
├── Pothole_Segmentation_YOLOv8-1/
│   ├── train/
│   ├── valid/
│   ├── data.yaml
│   └── dataset files
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── image.html
│   └── video.html
│
└── assets/
    ├── homepage.png
    ├── image_detection.png
    ├── image_report.png
    ├── video_detection.png
    ├── video_report.png
    ├── location_input.png
    ├── architecture.png
    └── demo.gif
```

---

## 🧠 Model Information

| Parameter | Value |
|------------|--------|
| Model | YOLOv8 |
| Task | Pothole Detection |
| Framework | Ultralytics |
| Weights | best.pt |
| Dataset | Roboflow Pothole Dataset |

---

## 🚀 System Workflow

```text
Upload Image / Video
          ↓
YOLOv8 Detection
          ↓
Pothole Counting
          ↓
Road Risk Assessment
          ↓
Location Input
          ↓
Report Generation
          ↓
Safety Advisory
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home Page](assets/homepage.png)

---

### 🖼️ Image Detection

![Image Detection](assets/image_detection.png)

---

### 📍 Location Input

Before generating the infrastructure report, users provide road location information to associate analysis results with a specific road segment.

![Location Input](assets/location_input.png)

---

### 📄 Image Report

![Image Report](assets/image_report.png)

---

### 🎥 Video Detection

![Video Detection](assets/video_detection.png)

---

### 📄 Video Report

![Video Report](assets/video_report.png)

---

## 🏗️ System Architecture

![Architecture](assets/architecture.png)

---

## 🎬 Demo

The following demonstration showcases the complete workflow of SmartRoad AI:

![Demo](assets/demo.gif)

---

## 📄 Sample Report

### Example Output

**Location:** Mumbai-Pune Highway

**Total Potholes Detected:** 38

**Risk Level:** 🔴 Critical

**Recommendation:**

Immediate road intervention and pothole patching required. Drivers should reduce speed and proceed with caution.

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/CoderKrish15/smartroad-ai.git
```

### Navigate to Project

```bash
cd smartroad-ai
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

---

## 🎯 Applications

- Smart City Infrastructure Monitoring
- Municipal Road Inspection
- Highway Safety Assessment
- Transportation Departments
- Infrastructure Analytics
- Road Maintenance Planning
- Asset Management Systems

---

## 🔮 Future Enhancements

- GPS Integration
- Real-Time Camera Monitoring
- Cloud Deployment
- Mobile Application
- Smart City Dashboard
- Severity-Based Pothole Ranking
- Historical Road Condition Tracking
- AI-Powered Repair Recommendation Engine

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps the project reach more developers and researchers.
