# 🧾 Invoice Processing AI

An AI-powered invoice processing system designed to automate invoice document processing, extract structured information, validate invoice data, and make invoice workflows more efficient using Google Cloud Document AI.

## 🚀 Overview

Invoice processing often involves manually reading documents, extracting fields, and validating information. This project aims to automate that workflow by combining a Python-based application with Google Cloud Document AI.

The project is structured to support document processing, API services, frontend interaction, testing, containerization, and deployment-oriented configuration.

## ✨ Key Features

- 📄 Automated invoice document processing
- 🤖 Google Cloud Document AI integration
- 🔍 Structured invoice data extraction
- ✅ Invoice data validation
- 🌐 Frontend interface for interacting with the application
- 🧩 Modular Python backend
- 🧪 Test structure for project validation
- 🐳 Docker-ready project structure
- ☸️ Kubernetes/Helm deployment configuration
- 📊 Monitoring configuration

## 🧠 How It Works

```text
Invoice Document
       │
       ▼
   Frontend
       │
       ▼
   Python API
       │
       ▼
Google Cloud Document AI
       │
       ▼
Extracted Invoice Data
       │
       ▼
Validation / Processing
       │
       ▼
Structured Output
```

## 🛠️ Tech Stack

- **Python**
- **Google Cloud Document AI**
- **FastAPI / Python API components**
- **HTML/CSS/JavaScript / Frontend components**
- **Docker**
- **Kubernetes**
- **Helm**
- **Git & GitHub**

## 📂 Project Structure

```text
invoice-processing-ai/
│
├── .github/                 # GitHub workflows and configuration
├── docker/                  # Docker-related configuration
├── frontend/                # Frontend application
├── helm/                    # Helm/Kubernetes deployment configuration
├── monitoring/              # Monitoring configuration
├── src/                     # Core application source code
│   ├── agents/
│   ├── api/
│   ├── auth/
│   ├── core/
│   └── utils/
├── tests/                   # Test files
├── .env.example             # Example environment configuration
├── .gitignore               # Git ignore rules
├── requirements.txt         # Python dependencies
├── nginx.conf               # Nginx configuration
├── test_credentials.py      # Google Cloud credential test
├── test_setup.py            # Project setup test
└── README.md
```

## ⚙️ Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/Abhimanyuphk/invoice-processing-ai.git
cd invoice-processing-ai
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
.env\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file from the example:

```powershell
Copy-Item .env.example .env
```

Then configure your Google Cloud Document AI values:

```env
GCP_PROJECT_ID=your-project-id
GCP_LOCATION=us
GCP_PROCESSOR_ID=your-processor-id
GOOGLE_APPLICATION_CREDENTIALS=path-to-service-account.json
```

> ⚠️ Never commit `.env` or Google Cloud service-account JSON credentials to GitHub.

## ☁️ Google Cloud Document AI

The application is designed to use Google Cloud Document AI for invoice document processing.

You need a Google Cloud project with the required Document AI services and a suitable processor configured before using the live Document AI processing workflow.

The exact processor configuration depends on the Google Cloud environment used for deployment.

## ▶️ Running the Project

After installing dependencies and configuring the environment:

```powershell
python -m src.api.main
```

If the project configuration uses a different application entry point, follow the corresponding configuration in the source code.

## 🧪 Testing

Run the setup test:

```powershell
python test_setup.py
```

Run the Google Cloud credential test:

```powershell
python test_credentials.py
```

## 🔐 Security

This repository intentionally excludes sensitive local configuration and credential files.

Do **not** upload:

```text
.env
*.json
invoice-processor-key.json
venv/
```

Use `.env.example` as the safe template for required environment variables.

## 🔮 Future Improvements

- Improve invoice field extraction and validation
- Add support for more invoice formats
- Add confidence-based extraction review
- Improve error handling and processing feedback
- Add stronger automated test coverage
- Add production deployment automation
- Add authentication and role-based access
- Improve monitoring and observability
- Add persistent invoice history and analytics

## 👨‍💻 Developer

**Abhimanyu Kumar**

B.Tech AIML student and aspiring AI Engineer interested in Artificial Intelligence, Generative AI, Machine Learning, automation, and emerging technologies.

GitHub: [Abhimanyuphk](https://github.com/Abhimanyuphk)

LinkedIn: [Abhimanyu Kumar](https://www.linkedin.com/in/abhimanyu143/)

Email: [abhimanyu@eventdevx.com](mailto:abhimanyu@eventdevx.com)

## 📄 License

This project does not currently specify a license.

If you plan to distribute or accept external contributions, consider adding an appropriate open-source license.

---

⭐ If you find this project useful, consider giving the repository a star!
