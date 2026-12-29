# ✨ Quote Generator with History

A simple web application built using Python Flask that fetches random advice from a free API and stores it in an SQLite database.

## 🌟 Features

- Fetch random advice using an external API.
- Display advice and its ID.
- Save advice in an SQLite database.
- Display the latest 10 entries.
- Prevent duplicate entries.
- Show friendly error messages if the API is unavailable.
- Store fetched date and time.

## 🛠️ Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Requests Library
- Advice Slip API

## 📂 Project Structure

```text
quote-generator-with-history/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## 🚀 Installation

1. Clone the repository:

```bash
git clone https://github.com/AfvanaA/quote-generator-with-history.git
```

2. Open the project folder:

```bash
cd quote-generator-with-history
```

3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🌐 Live Demo

https://afvana.pythonanywhere.com/

## 🔗 API Used

Advice Slip API:

https://api.adviceslip.com/advice

## 💾 Database

SQLite is used to store advice text, author/reference ID, and fetched date and time.

## 👩‍💻 Developer

Afvana A
