# AI Text Transformer

A simple web application that uses Google's Gemini AI to transform text based on the user's selected action.

## Features

* Summarize text
* Simplify text
* Make text professional
* Fix grammar and spelling
* Generate key points

## Technologies Used

* Python
* Flask
* Google Gemini API
* HTML
* CSS
* JavaScript

## Project Structure

```text
ai-text-transformer/
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
└── .gitignore
```

## How to Run

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

5. Run the application:

```bash
python app.py
```

6. Open `http://127.0.0.1:5000` in your browser.

## Note

The Gemini API key is stored in a `.env` file and is not included in the repository for security reasons.
