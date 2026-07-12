# 🛡️ LEXGUARD — AI Rights & Contract Intelligence

LEXGUARD is an AI-powered contract intelligence platform that helps users identify risky, exploitative, and ambiguous clauses in legal contracts using explainable multi-agent AI reasoning.

Built for **PromptWars**, an AI prototyping competition organized in collaboration with **Google, Scaler School of Technology, and Ascent**.

---

## 🚀 Deployment Status

LEXGUARD was successfully containerized using **Docker** and deployed on **Google Cloud Run**.

> ⚠️ **Note:** The live demo is currently unavailable because the cloud credits used for hosting have expired. The complete source code and deployment configuration are available in this repository.

---

## 📌 Problem Statement

Legal contracts are often difficult for non-lawyers to understand. Users may unknowingly agree to:

* Exploitative clauses
* Hidden liabilities
* Restrictive obligations
* Ambiguous legal language

LEXGUARD simplifies contract understanding through explainable AI-driven legal reasoning, helping users better understand potential risks and obligations before agreeing to a contract.

---

## 🧠 Guardian Stack Architecture

LEXGUARD uses a multi-agent reasoning framework called the **Guardian Stack**. Each AI agent analyzes the contract from a different perspective.

### 🔍 Auditor

The Auditor focuses on identifying legal and contractual risks.

* Detects risky clauses
* Identifies potential liabilities
* Extracts relevant contract sections
* Evaluates legal obligations

### ⚠️ Adversary

The Adversary analyzes the contract from a worst-case perspective.

* Identifies potentially exploitative terms
* Simulates worst-case scenarios
* Detects hidden risks
* Explains potential legal vulnerabilities

### 🧠 Translator

The Translator converts complex legal analysis into understandable insights.

* Converts legal language into plain English
* Explains the practical impact of clauses
* Provides severity scoring
* Suggests possible negotiation improvements

---

## ✨ Features

* 📄 Contract Upload Support
* 🔍 AI-Powered Contract Risk Analysis
* ⚠️ Risk and Severity Scoring
* 🧠 Explainable AI Reasoning
* 🤖 Multi-Agent Analysis
* 🎭 Worst-Case Scenario Simulation
* 💬 Plain-English Legal Explanations
* 🛡️ Guardian Stack Architecture
* 🐳 Docker Containerization
* ☁️ Deployment on Google Cloud Run
* 🎨 Interactive Streamlit Dashboard

---

## 🛠️ Tech Stack

| Technology       | Purpose                      |
| ---------------- | ---------------------------- |
| Python           | Core application development |
| Streamlit        | Interactive web interface    |
| Gemini 2.5 Flash | AI-powered contract analysis |
| Google Cloud Run | Cloud deployment             |
| Docker           | Application containerization |

---

## 📂 Project Structure

```text
lexguard-contract-ai/
├── app.py
├── requirements.txt
├── Dockerfile
├── README.md
├── .env.example
├── .gitignore
└── samples/
    └── employment_contract_mock.txt
```

---

## ⚙️ How It Works

1. The user uploads a legal contract.

2. The contract is processed by the **Guardian Stack**.

3. The **Auditor** identifies risky clauses, liabilities, and contractual obligations.

4. The **Adversary** evaluates hidden risks and simulates potential worst-case scenarios.

5. The **Translator** converts the analysis into clear, understandable language.

6. The final results are presented through an interactive dashboard with risk explanations and severity insights.

---

## 🏗️ Architecture Overview

```text
                    ┌──────────────────────┐
                    │   Contract Upload    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Gemini 2.5 Flash  │
                    └──────────┬───────────┘
                               │
                               ▼
                  ┌──────────────────────────┐
                  │      Guardian Stack      │
                  └────────────┬─────────────┘
                               │
               ┌───────────────┼───────────────┐
               │               │               │
               ▼               ▼               ▼
        ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
        │   Auditor   │ │  Adversary  │ │ Translator  │
        └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
               │               │               │
               └───────────────┼───────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Risk Assessment    │
                    │ Severity & Insights  │
                    └──────────────────────┘
```

---

## 🚀 Running the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/rakesh94m/lexguard-contract-ai.git
cd lexguard-contract-ai
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Environment

Create a `.env` file and add the required API credentials.

```text
GOOGLE_API_KEY=your_api_key_here
```

> Never commit API keys or sensitive credentials to GitHub.

### 4. Run the Application

```bash
streamlit run app.py
```

---

## 🐳 Running with Docker

Build the Docker image:

```bash
docker build -t lexguard .
```

Run the container:

```bash
docker run -p 8080:8080 lexguard
```

---

## ☁️ Cloud Deployment

LEXGUARD was containerized using **Docker** and successfully deployed as a serverless application using **Google Cloud Run**.

The deployment demonstrates experience with:

* Application containerization
* Cloud-native deployment
* Environment configuration
* Serverless application hosting
* AI API integration

> **Current Status:** The hosted demo is temporarily unavailable because the cloud credits used for deployment have expired.

---

## ⚠️ Disclaimer

LEXGUARD is an AI-powered educational and analytical tool designed to help users better understand legal contracts.

It does **not** provide professional legal advice and should not be used as a substitute for consultation with a qualified legal professional.

---

## 👨‍💻 Author

**Rakesh Meesa**

B.Tech Computer Science and Engineering (Artificial Intelligence)
Amrita Vishwa Vidyapeetham

* GitHub: https://github.com/rakesh94m
* LinkedIn: https://www.linkedin.com/in/rakesh-meesa-237656308

---

## 📄 License

This project was developed as part of **PromptWars** for educational and prototyping purposes.

---

⭐ If you found this project interesting, consider giving the repository a star!
