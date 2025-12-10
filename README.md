# React Expense Tracker

A modern, full-stack expense tracking application built with **React** (Vite + Tailwind CSS) and **Flask**.

## Features

-   **Dashboard**: Visualize your spending with interactive graphs (Pie Charts & Area Charts).
-   **Expense Tracking**: Add, view, and delete transactions.
-   **Budget Management**: Set monthly budgets and track your progress with visual indicators.
-   **Responsive Design**: A premium, dark-themed UI that works on desktop and mobile.
-   **Currency Support**: Native support for Indian Rupees (₹).
-   **Categorization**: Organize expenses by categories like Food, Transport, Shopping, etc.

## Tech Stack

-   **Frontend**: React.js, Vite, Tailwind CSS, Recharts, Lucide React, Framer Motion.
-   **Backend**: Python, Flask, Flask-CORS.

## Prerequisites

-   **Node.js** (v14+ recommended)
-   **Python** (v3.8+ recommended)

## Installation & Setup

### 1. Backend Setup (Flask)

Open a terminal and navigate to the project root:

```bash
# Install dependencies
pip install -r backend/requirements.txt

# Start the Flask API server
python backend/app.py
```

The backend API will run on `http://127.0.0.1:5000`.

### 2. Frontend Setup (React)

Open a **new** terminal window and navigate to the `frontend` directory:

```bash
cd frontend

# Install Node dependencies
npm install

# Start the Development Server
npm run dev
```

The application will run on `http://localhost:5173`.

## Usage

1.  Open your browser to `http://localhost:5173`.
2.  **Add an Expense**: Go to the 'Expenses' tab or use the form to add a new transaction.
3.  **View Dashboard**: See your Spending by Category and Monthly Trend graphs update instantly.
4.  **Set Budget**: Go to the 'Budgets' tab to set your monthly limit and see if you are on track.

## Project Structure

-   `backend/`: Contains the Flask API (`app.py`) and data storage.
-   `frontend/`: Contains the React application (`src/`, `public/`, `package.json`).
-   `expense_tracker.py`: Legacy CLI version of the tracker.
