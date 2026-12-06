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

## AI-Use Reflection

### 1. What did the AI help you do that you couldn't have done alone?

AI helped me learn how to use Streamlit to turn my Python
code into an interactive web application. Before this
project, I did not know how to create a dashboard with
interactive charts and dropdown menus. AI also helped me
understand how to connect player statistics to visual
charts and publish my application online.

### 2. What did you not learn because the AI did it for you?

I still need more practice with Streamlit syntax and
interactive charts. I understand what the dashboard does
and how the player statistics are calculated, but I
would probably need documentation or additional help
to recreate the entire dashboard from memory. This is
something I want to practice in future projects.

### 3. Where did you reject or redirect the AI's approach, and how did you know?

[During the development of my dashboard, I noticed an indentation problem in the code suggested by AI. The dashboard section was not working correctly because the `st.header()` line was not properly aligned. I corrected the indentation and ran the application again to check the result. This helped me understand why indentation is important in Python and why I should always test AI-generated code instead of assuming it is correct.]