# ❄️ WarmthLink — Winter Shelter & Donation Finder

Built for **WeMakeDevs × AWS Winter Hacks 2026**.

WarmthLink is a lightweight, serverless web application that connects people in need with nearby winter shelters, warm clothing drives, and community support during cold waves.

## 🚀 Features
- **Live Directory:** Filter winter shelters, blanket drives, and food kitchens by category.
- **Community Submissions:** Add new local relief points or festive donation drives instantly.
- **Lightweight & Fast:** Zero heavy dependencies; loads instantly on low-bandwidth connections.

## 🏗️ Architecture & AWS Stack
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (hosted on **Amazon S3**)
- **Backend:** Python serverless API (**AWS Lambda** + **Amazon API Gateway**)
- **Database:** **Amazon DynamoDB** (`WarmthLinkEntries` table)
- **Open Source:** **AWS SAM** & **Boto3 (AWS SDK for Python)**

## 📂 Project Structure
- `index.html` — Interactive frontend application
- `lambda_function.py` — AWS Lambda function for reading/writing entries to DynamoDB
- `README.md` — Project documentation
