# Quote Generator with History

A simple web application built using Python Flask that fetches random advice from an online API and stores the fetched results in an SQLite database.

## Features

- Generate new random advice.
- Display the latest advice.
- Store generated advice in an SQLite database.
- Display the last 10 entries in history.
- Prevent duplicate entries.
- Show a friendly error message if the API is unavailable.
- Simple and responsive user interface.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Requests
- Advice Slip API

## Project Structure

```text
quote-generator-with-history/
│
├── app.py
├── requirements.txt
├── quotes.db
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ThanseerH396/quote-generator-with-history.git
```

### 2. Open the Project Folder

```bash
cd quote-generator-with-history
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000/
```

## API Used

Advice Slip API:

https://api.adviceslip.com/advice

The application fetches advice from the API using Python Requests.

## Database

SQLite is used to store the generated advice.

Each entry contains:

- ID
- Advice Text
- Author Reference
- Fetched Date and Time

## Live Demo

https://afvana.pythonanywhere.com/

## Author

ThanseerH396
