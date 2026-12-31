# OIBSIP_Pythonprogramming_2
# BMI Calculator – Python Project

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![GUI](https://img.shields.io/badge/GUI-Tkinter-orange)
![Database](https://img.shields.io/badge/Database-SQLite-green)
![Visualization](https://img.shields.io/badge/Visualization-Matplotlib-blue)
![Project](https://img.shields.io/badge/Internship-EdBytes-purple)

## 📌 Project Overview

The **BMI Calculator** is a Python-based application developed .

The project calculates Body Mass Index (BMI) using a person's weight and height. It includes two implementation levels:

- **Beginner Level:** A simple command-line application using Python's `input()` function.
- **Advanced Level:** A desktop GUI application developed using Tkinter, with SQLite database integration, multi-user support, calculation history, and Matplotlib graph visualization.

The project demonstrates Python programming, GUI development, database management, input validation, and data visualization.

## 🎯 Project Objectives

- Develop a BMI calculation program using Python.
- Implement input validation and exception handling.
- Create a user-friendly graphical interface.
- Support multiple users through name-based registration.
- Store calculation records using SQLite.
- Display historical records and graphical trends.

## ✨ Features

### 1. Beginner Version

- Accepts weight in kilograms.
- Accepts height in metres.
- Calculates BMI using the standard formula.
- Displays BMI up to two decimal places.
- Displays an educational adult BMI category.
- Handles invalid and non-numeric inputs.
- Prevents zero and negative values.

### 2. Advanced Version

- Interactive Tkinter desktop application.
- Name-based user registration.
- Multiple-user support.
- Separate history for each user.
- SQLite database integration.
- Colour-coded result display.
- Historical record viewing.
- BMI history graph using Matplotlib.
- Input validation and database error handling.
- Persistent records across application restarts.

## 🧮 BMI Formula

BMI is calculated using:

**BMI = Weight (kg) / Height (m)²**

### Educational Adult BMI Categories

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal |
| 25.0 – 29.9 | Overweight |
| 30.0 and above | Obese |

**Note:** These are adult reference categories for educational programming purposes. They are not appropriate for assessing teenagers, whose growth is evaluated using age- and sex-specific references.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| SQLite | Database management |
| Matplotlib | Graph visualization |
| datetime | Recording date and time |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
BMI-Calculator/
│
├── beginner/
│   ├── __init__.py
│   └── beginner_calculator.py
│
├── advanced/
│   ├── __init__.py
│   ├── database.py
│   ├── gui.py
│   ├── graph.py
│   ├── test_database.py
│   └── test_calculator.py
│
├── screenshots/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.x
- Visual Studio Code (recommended)
- Git (for GitHub upload)

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd BMI-Calculator
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it in Windows CMD:

```cmd
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## ▶️ How to Run

### Beginner Application

```bash
python main.py
```

Select option `1` from the menu.

### Advanced GUI Application

Run directly:

```bash
python -m advanced.gui
```

Alternatively, run `python main.py` and select option `2`.

## 🗄️ Database Functionality

The advanced application uses SQLite to maintain two main tables:

**Users Table**
- User ID
- User name

**BMI Records Table**
- Record ID
- User ID
- Weight
- Height
- BMI
- Category
- Recorded date and time

Each user's records are associated with their unique user ID, ensuring separate calculation histories.

The database file is generated automatically when the application initializes.

## 📊 Graph Visualization

Matplotlib is used to visualize historical BMI calculation records.

The graph displays:
- Recorded dates and times.
- Calculated BMI values.
- Historical data for the selected user.

## 🧪 Testing

Run calculator tests:

```bash
python -m advanced.test_calculator
```

Run database tests:

```bash
python -m advanced.test_database
```

Testing covers:
- BMI calculation.
- Category classification.
- Invalid input handling.
- Zero and negative value validation.
- User registration.
- Database record storage.
- User-specific history separation.

## 📸 Screenshots

Add your application screenshots to the `screenshots/` directory.

Suggested screenshots:

1. Beginner CLI calculator.
2. Advanced GUI home screen.
3. Name registration interface.
4. Calculation result.
5. User history window.
6. BMI history graph.
7. Successful test execution.

## 📚 Learning Outcomes

Through this project, I gained practical experience in:

- Python functions and modular programming.
- Exception handling and input validation.
- Tkinter GUI development.
- SQLite database operations.
- Multi-user application development.
- Data visualization using Matplotlib.
- Software testing and debugging.
- Git and GitHub project management.

## 👨‍💻 Author

**Manthan Mahakal**
**Task:** Task 2 – BMI Calculator  
**Domain:** Python Programming

## 📄 License

This project is developed for educational and internship purposes.
