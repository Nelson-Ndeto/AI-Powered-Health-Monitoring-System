# AI-Powered Health Monitoring System

This project monitors health metrics from wearable devices (e.g., smartwatches, fitness trackers) and provides anomaly detection and personalized recommendations. It features a web-based dashboard to view real-time metrics, alerts, and historical trends.

---

## **Features**

- Real-time monitoring of heart rate and blood oxygen.
- Anomaly detection using machine learning (Isolation Forest).
- Visual dashboard for metrics and alerts.
- Simulated dataset for testing and development.
- Flask web app with optional Docker deployment.

---

## **Folder Structure**

```
AI-Powered-Health-Monitoring/
├── README.md
├── requirements.txt
├── data/
│   └── simulated_health_data.csv
├── notebooks/
│   └── health_data_analysis.ipynb
├── models/
│   └── anomaly_detection_model.pkl
├── app/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   └── style.css
│   └── utils.py
├── scripts/
│   ├── simulate_data.py
│   └── train_model.py
└── Dockerfile
```

---

## **Installation**

1. **Clone the repository:**

```bash
git clone <repository_url>
cd AI-Powered-Health-Monitoring
```

2. **Create a Python virtual environment (optional but recommended):**

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

---

## **Usage**

### 1. Generate Simulated Health Data

```bash
python scripts/simulate_data.py
```
- This will create `simulated_health_data.csv` in the `data/` folder.

### 2. Train the Anomaly Detection Model

```bash
python scripts/train_model.py
```
- The trained model will be saved in `models/anomaly_detection_model.pkl`.

### 3. Run the Flask Web App

```bash
python app/app.py
```
- Access the dashboard at: [http://127.0.0.1:5000](http://127.0.0.1:5000)
- The latest health metrics and anomaly status are displayed in real-time.

---

## **Optional: Docker Deployment**

### Build Docker image:

```bash
docker build -t ai-health-monitor .
```

### Run Docker container:

```bash
docker run -p 5000:5000 ai-health-monitor
```
- Access the app at: [http://localhost:5000](http://localhost:5000)

> ⚠️ Note: Docker must be installed and running. On Windows Home, you may need WSL2 enabled.

---

## **Jupyter Notebook**

- `notebooks/health_data_analysis.ipynb` contains EDA (exploratory data analysis) and visualization of health metrics.
- Run using:

```bash
jupyter notebook notebooks/health_data_analysis.ipynb
```

---

## **Dependencies**

- Python 3.10+
- Flask
- pandas
- numpy
- scikit-learn
- matplotlib
- seaborn
- joblib

---

## **License**

This project is for educational purposes. You may modify and use it for learning or demonstration purposes.

---
