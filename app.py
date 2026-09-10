from flask import Flask
import os
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def home():
    return {
        "application": "Python Azure App Service Demo",
        "status": "Running",
        "environment": os.getenv("ENVIRONMENT", "Development"),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "hostname": os.getenv("WEBSITE_HOSTNAME", "Local"),
        "timestamp": datetime.utcnow().isoformat()
    }


@app.route("/health")
def health():
    return {
        "status": "UP",
        "message": "Application is healthy"
    }


@app.route("/info")
def info():
    return {
        "application": "Python Flask Application",
        "platform": "Azure App Service",
        "deployment": "GitHub Actions",
        "environment": os.getenv("ENVIRONMENT", "Development")
    }


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))