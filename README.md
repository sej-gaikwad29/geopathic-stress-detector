# Geopathic Stress Detection System

## 📌 Overview
This project predicts whether a given location is a **Normal Zone** or a **Geopathic Stress Zone** based on environmental data.

## ⚙️ Tech Stack
- Python
- Streamlit (Frontend)
- FastAPI (Backend)
- Scikit-learn (Isolation Forest Model)
- Docker

## 📊 Input Features
- Temperature
- Magnetic Field
- Soil Vibration

## 🚀 How It Works
1. User enters input in Streamlit UI
2. Data is sent to FastAPI backend
3. Backend uses trained Isolation Forest model
4. Prediction is returned (Normal / Stress Zone)

## 🐳 Docker
Backend is containerized using Docker for consistent deployment.

## ▶️ How to Run

### Run Backend (Docker)
```bash
docker build -t stress-app .
docker run -p 8000:8000 stress-app
streamlit run app.py