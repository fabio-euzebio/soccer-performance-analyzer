# ⚽ Soccer Performance Analyzer

**Author:** Fabio Euzebio de Paula

**Course:** CSCI 1003 - Capstone Project

## Project Description

The Soccer Performance Analyzer is a web application
built with Python and Streamlit.

It allows users to register soccer players, save their
data, calculate performance statistics, and compare
players using interactive charts.

I chose this project because I am a soccer player
and a Data Science student. I wanted to combine my
interest in soccer with programming and data analysis.

## Features

- Register soccer players.
- Save player data in a CSV file.
- Load previously registered players.
- Display player information in a table.
- Calculate goals per match.
- Calculate goals per 90 minutes.
- Calculate assists per 90 minutes.
- Calculate total goal contributions.
- Compare players using interactive bar charts.

## Technologies Used

- Python - Main programming language.
- Streamlit - Web application and interactive dashboard.
- CSV - Saving and loading player data.
- Markdown - Project documentation.
- Visual Studio Code - Code development.

## How to Run

1. Make sure Python is installed on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Install the required library:

```bash
python -m pip install -r requirements.txt
```

5. Run the application:

```bash
python -m streamlit run app.py
```

6. The application will open in your web browser.

## Project Structure

```text
soccer-performance-analyzer/
├── app.py
├── players.csv
├── requirements.txt
└── README.md
```

- **app.py:** Main application code.
- **players.csv:** Stores registered player data.
- **requirements.txt:** Contains the required Python library.
- **README.md:** Explains the project and how to run it.

## Live Demo

Try the Soccer Performance Analyzer online:

[Launch Application](https://soccer-performance-analyzer-6ssrtvrrls8vornolnuyrk.streamlit.app)