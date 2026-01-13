# Data-Processing-and-Visualize
---

## Overview

This project consists of two main components:

1. **Flask API (`api.py`)**

   * Fetches student results from a SQLite database
   * Returns data in JSON format

2. **Data Visualization Script (`visualize.py`)**

   * Consumes the API using `requests`
   * Analyzes data with `pandas`
   * Visualizes results using `matplotlib`

---

## Features

* RESTful API using Flask
* SQLite database integration
* JSON-based data exchange
* Student average score calculation
* Top 10 students visualization
* Subject-wise average marks chart

---

## Technology Stack

* Python 3
* Flask
* SQLite
* Requests
* Pandas
* Matplotlib

---

## Project Structure

```
.
├── api.py                 # Flask API
├── visualize.py           # Data analysis & visualization
├── StudentDatabase.db     # SQLite database
├── README.md              # Documentation
```

---

## Setup & Installation

Install required Python libraries:

```bash
pip install flask requests pandas matplotlib
```

---

##  Running the Project

### Start the Flask API

```bash
python api.py
```

The API will run at:

```
http://127.0.0.1:5000/students
```

---

### Run the Visualization Script

In a new terminal:

```bash
python visualize.py
```

This will:

* Fetch student data from the API
* Calculate average marks
* Display:

  * **Top 10 students by average score**
  * **Subject-wise average marks**

---

##  API Endpoint

### Get Students

```
GET /students
```

**Description:**
Returns up to 20 student records from the database.

---

### Sample API Response

```json
[
  {
    "Student_ID": 1,
    "Student_Name": "Rahul",
    "Hindi": 78,
    "English": 82,
    "Science": 75,
    "Maths": 88,
    "History": 70,
    "Geograpgy": 73,
    "Total": 466,
    "Results": "Pass"
  }
]
```

---

##  Visualizations

* **Bar Chart:** Top 10 students by average score
* **Bar Chart:** Subject-wise class average

These charts are generated using **Matplotlib**.

---

## Database Details

**Database:** `StudentDatabase.db`
**Table:** `student_results`

**Columns:**

* Student_ID
* Student_Name
* Hindi
* English
* Science
* Maths
* History
* Geograpgy
* Total
* Results

---

##  Notes & Limitations

* API is read-only (GET only)
* Limited to 20 records
* No authentication
* Assumes API is running before visualization script

---


dd pagination and filters
* Imp
