# 🏠 House Price Prediction MLOps Project

## 📌 Project Overview

This project demonstrates an end-to-end MLOps pipeline for predicting Bangalore house prices using a Machine Learning model packaged with BentoML and deployed using Docker and Kubernetes. The application is monitored using Prometheus and Grafana to provide production-ready observability.

The project covers the complete lifecycle from model packaging to deployment and monitoring.

---

## 🚀 Features

- House Price Prediction using Machine Learning
- Model Packaging with BentoML
- Docker Containerization
- Kubernetes Deployment
- REST API for Predictions
- Prometheus Metrics Collection
- Grafana Dashboard Monitoring

---

## 🛠️ Tech Stack

- Python
- Scikit-learn
- BentoML
- Docker
- Kubernetes
- Prometheus
- Grafana

---

## 📂 Project Structure

```text
housepricebento/
│
├── service.py              # BentoML service
├── save_model.py           # Save trained model to BentoML
├── model.pkl               # Trained ML model
├── columns.json            # Model input columns
├── Dockerfile              # Docker configuration
├── bentofile.yaml          # BentoML build configuration
├── deployment.yaml         # Kubernetes Deployment
├── service.yaml            # Kubernetes Service
├── requirements.txt        # Python dependencies
├── README.md
│
├── architecture/
│
└── screenshots/
```

---

## ⚙️ How to Run the Project

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start BentoML Service

```bash
bentoml serve service:svc
```

The API will be available at:

**Local BentoML**

```
http://localhost:3000
```

**When using Kubernetes Port Forward**

```bash
kubectl port-forward svc/house-price-service 3001:3000
```

Then access:

```
http://localhost:3001
```

### 3. Build Docker Image

```bash
docker build -t house-price-service:1.0 .
```

### 4. Deploy to Kubernetes

```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

### 5. Verify Deployment

```bash
kubectl get pods
kubectl get svc
```

---

## 📊 Monitoring

The deployed BentoML service exposes Prometheus metrics.

Prometheus collects application metrics, and Grafana visualizes them through dashboards.

Metrics include:

- HTTP Request Count
- Request Latency
- Response Status Codes
- API Performance

---

## 🏗️ Architecture

The following diagram illustrates the end-to-end MLOps workflow used in this project.

<p align="center">
  <img src="architecture/architecture.png" alt="MLOps Architecture" width="1000">
</p>

---

## 📸 Screenshots

### BentoML API

![API](screenshots/api.png)

### Kubernetes Deployment

![Kubernetes](screenshots/kubernetes.png)

### Prometheus Metrics

![Prometheus](screenshots/prometheus.png)

### Grafana Dashboard

![Grafana](screenshots/grafana.png)

---


## 📈 Future Improvements

- CI/CD pipeline using GitHub Actions
- Model versioning with MLflow
- Data versioning with DVC
- Automated retraining pipeline
- Cloud deployment on AWS

---

## 👩‍💻 Author

**Krishnaveni**

MLOps |  Machine Learning

---
