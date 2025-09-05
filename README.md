# Docker Flask MySQL App 🚀

This is a simple **Flask web application** connected to a **MySQL database**, containerized using **Docker & Docker Compose**.  
It’s a basic example of running a multi-container application for learning DevOps & Cloud.

---

## 🔹 Features
- Flask web app running in a container  
- MySQL database container with persistent storage (Docker volume)  
- Docker Compose used for easy multi-container management  

---

## 🔹 Project Structure
docker-flask-app/
├── app.py # Flask application code
├── requirements.txt # Python dependencies
├── Dockerfile # Build instructions for Flask app
├── docker-compose.yml # Compose file to run app + db
└── README.md # Project documentation
