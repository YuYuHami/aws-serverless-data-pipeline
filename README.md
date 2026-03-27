# 🚀 AWS Serverless Data Pipeline  
Event-Driven Data Ingestion and Processing using Python, S3, and Lambda

---

## 📝 Overview

This project implements a **serverless, event-driven data pipeline** using AWS and Python.

The system ingests real-time data from an external API (**SpaceX launch data**), stores it in cloud storage, and triggers automated processing using AWS Lambda.

The goal of this project is to:

- Build a functional cloud-based data pipeline
- Ingest real-time API data using Python
- Store and manage data using AWS S3
- Implement event-driven processing using AWS Lambda
- Demonstrate understanding of serverless architecture

---

## 🧠 Architecture

```

API (SpaceX) → Python Script → AWS S3 → AWS Lambda → Logs / Processing

```

---

## ⚙️ How It Works

### 1. Data Ingestion (`main.py`)

- Calls the SpaceX API to retrieve the latest launch data
- Converts response into structured JSON
- Saves output locally as `spacex_launch.json`

---

### 2. Cloud Storage (AWS S3)

- JSON file is uploaded to an S3 bucket
- Acts as a scalable, cloud-based data storage layer

---

### 3. Event-Driven Processing (AWS Lambda)

- Lambda function is triggered automatically when a file is uploaded to S3
- Extracts metadata such as:
  - Bucket name
  - File name
- Logs event details using CloudWatch

---

## 📁 Project Structure

```

aws-serverless-data-pipeline/
├── main.py                # API ingestion script (SpaceX data)
├── lambda_function.py     # AWS Lambda processing function
├── requirements.txt       # Python dependencies
├── spacex_launch.json     # Sample output data
└── README.md

```

---

## ⚙️ How to Run

### 📥 1. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### ▶️ 2. Run Data Ingestion

```bash
python main.py
```

* Generates:

```text
spacex_launch.json
```

---

### ☁️ 3. Upload to AWS S3

* Upload the generated JSON file to your S3 bucket
* This triggers the Lambda function automatically

---

### ⚡ 4. Verify Lambda Execution

* Go to AWS Lambda → Monitor → CloudWatch Logs
* Confirm logs show:

  * Lambda triggered
  * File name and bucket info

---

## 🧪 Key Features

* Real-time API data ingestion using Python
* Cloud-based storage with AWS S3
* Event-driven architecture using AWS Lambda
* Serverless design with no persistent infrastructure
* Automated pipeline triggered by data upload events

---

## 🛠️ Tech Stack

* Python
* AWS S3
* AWS Lambda
* REST APIs
* CloudWatch (logging)

---

## 📌 Key Concepts Demonstrated

* Serverless computing
* Event-driven systems
* Data pipeline architecture
* API integration
* Cloud storage and processing

---

## 🔮 Future Improvements

* Automate ingestion using scheduled Lambda (EventBridge)
* Integrate CI/CD using GitHub + AWS CodePipeline
* Add data transformation and validation within Lambda
* Store processed outputs back into S3

---

## 👩‍💻 Author

**Yousra H.**
Data Engineering & Cloud Systems Focus
