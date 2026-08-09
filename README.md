# 🚀 Insurance Premium Category Predictor

[![Live Demo](https://img.shields.io/badge/Demo-Live_App-brightgreen)](http://localhost:8501/) 

## 📌 Project Overview
This is an end-to-end deployed machine learning application that predicts the premium category for an insurance customer based on their demographic and occupational data. The project features a decoupled architecture, separating the machine learning backend from the user interface, and is containerized for robust deployment.

## 🏗️ Architecture
The system is built using a modern microservices approach:
*   **Frontend:** A user-friendly interactive web interface built with Streamlit.
*   **Backend:** A high-performance REST API built with FastAPI that serves the machine learning model.
*   **Deployment:** The backend is fully containerized using Docker and hosted on an AWS EC2 instance.

## 🛠️ Tech Stack
*   **Machine Learning:** Python, Scikit-Learn, Pandas
*   **Backend API:** FastAPI, Uvicorn, Pydantic
*   **Frontend UI:** Streamlit
*   **DevOps & Cloud:** Docker, Docker Hub, AWS (EC2)

---

## 💻 How to Run Locally

If you want to test the application on your own machine, follow these steps:

### 1. Clone the Repository
`git clone https://github.com/[YOUR_USERNAME]/[YOUR_REPO_NAME].git`
`cd [YOUR_REPO_NAME]`

### 2. Set Up the Backend (FastAPI)
Navigate to the backend directory, install the requirements, and start the server:
`pip install -r requirements.txt`
`uvicorn main:app --reload`
*The backend will now be running at http://16.171.196.221:8000/docs*

### 3. Set Up the Frontend (Streamlit)
Open a new terminal window, ensure your requirements are installed, and launch the UI:
`streamlit run frontend.py`
*The frontend will open in your browser at http://localhost:8501*

---

## 🐳 Docker Deployment

To build and run the backend container locally exactly as it runs on AWS:

`docker build -t insurance_api .`
`docker run -d -p 8000:8000 insurance_api`

---

## 🔌 API Endpoints
The FastAPI backend provides automatically generated interactive documentation (Swagger UI). 

*   **POST `/predict`**: Accepts a JSON payload of user features (age, weight, height, income, etc.) and returns the predicted premium category along with model confidence scores.
*   **GET `/health`**: A simple health check endpoint to verify the server is running.

---

## 🚀 Future Enhancements
*   Implement CI/CD pipelines using GitHub Actions for automated AWS deployments.
*   Migrate infrastructure to a managed container service (AWS ECS/EKS).
*   Integrate model monitoring (e.g., MLflow) to track prediction drift over time.
*   Secure the API endpoints behind an HTTPS load balancer with a custom domain.

