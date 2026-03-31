# 🚀 API Data Ingestion Pipeline (REST API → MySQL)

## 📌 Overview

This project is an end-to-end **API Data Ingestion Pipeline** built using Python. It extracts data from a REST API, transforms and validates it, and loads it into a MySQL database. The project also includes logging, API testing, and a dashboard for visualization.

---

## 🎯 Key Features

* Extract data from REST APIs using Python
* Transform nested JSON into structured tabular format
* Perform data validation (null checks, duplicates, format checks)
* Load processed data into MySQL database
* Maintain logs for tracking pipeline execution
* Test APIs using Postman
* Visualize data using Streamlit dashboard

---

## 🛠️ Tech Stack

* **Programming:** Python
* **Libraries:** requests, pandas
* **Database:** MySQL
* **API Testing:** Postman
* **Visualization:** Streamlit

---

## 🧩 Project Workflow

1. **API Testing (Postman)**

   * Tested API endpoints
   * Verified response structure and status codes

2. **Data Extraction**

   * Fetched data from REST API using `requests`

3. **Data Transformation**

   * Converted JSON to structured format using `pandas`

4. **Data Validation**

   * Checked for null values
   * Removed duplicates
   * Validated data formats

5. **Data Loading**

   * Inserted clean data into MySQL database

6. **Logging**

   * Tracked pipeline execution and errors

7. **Dashboard**

   * Built Streamlit dashboard for data visualization

---

## 📁 Project Structure

```
api_pipeline_project/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── pipeline.log
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── main.py
│
├── utils/
│   └── logger.py
│
├── postman/
│   └── api_pipeline_postman_collection.json
│
├── dashboard.py
├── config.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd api_pipeline_project
```

### 2. Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup MySQL database

```sql
CREATE DATABASE api_pipeline;

CREATE TABLE users (
    id INT PRIMARY KEY,
    name VARCHAR(100),
    username VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(50),
    website VARCHAR(100)
);
```

### 5. Run the pipeline

```bash
python -m scripts.main
```

### 6. Run dashboard

```bash
streamlit run dashboard.py
```

---

## 📊 Sample Output

* Data successfully loaded into MySQL
* Logs generated in `logs/pipeline.log`
* Dashboard displays user data with filtering options

---
## 📸 Screenshots

### Pipeline Execution
![Pipeline](screenshots/pipeline.png)

### Database Output
![Database](screenshots/database.png)

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Postman Testing
![Postman](screenshots/postman.png)

---

## 🧪 API Testing

* API endpoints tested using Postman
* Exported collection included in `/postman` folder

---

## 💡 Key Learnings

* Built a complete ETL pipeline from scratch
* Learned handling of JSON data and APIs
* Implemented data validation and logging
* Understood real-world data ingestion workflows

---

## 🚀 Future Improvements

* Add Airflow for pipeline orchestration
* Integrate real-world APIs with authentication
* Deploy dashboard online
* Add Docker for containerization

---

## 💬 Author

Aditi Srivastava
Engineering Student | Data Engineer

---
