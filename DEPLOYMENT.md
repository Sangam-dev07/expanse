# Deployment Guide

Follow these steps to deploy your **React Frontend to Netlify** and **Flask Backend to Render**.

## Prerequisite: GitHub
1.  Push this entire project (`expo` folder) to a **GitHub Repository**.

---

## Part 1: Backend Deployment (Render)

We will use Render.com to host the Python server.

1.  **Sign up/Log in** to [Render.com](https://render.com).
2.  Click **New +** -> **Web Service**.
3.  Connect your **GitHub Repository**.
4.  Configure the service:
    *   **Name**: `expense-tracker-backend` (or similar)
    *   **Root Directory**: `backend` (Important!)
    *   **Runtime**: `Python 3`
    *   **Build Command**: `pip install -r requirements.txt`
    *   **Start Command**: `gunicorn app:app`
5.  Click **Create Web Service**.
6.  **Wait**: It will take a few minutes. Once live, copy the **onrender.com URL** (e.g., `https://expense-backend.onrender.com`).

> **Note**: On the free tier, your server will "sleep" after 15 minutes of inactivity. It may take 50 seconds to wake up when you first visit it.

---

## Part 2: Frontend Deployment (Netlify)

We will use Netlify to host the React application.

1.  **Sign up/Log in** to [Netlify.com](https://netlify.com).
2.  Click **Add new site** -> **Import from Git**.
3.  Connect your **GitHub Repository**.
4.  Configure the build settings:
    *   **Base directory**: `frontend`
    *   **Build command**: `npm run build`
    *   **Publish directory**: `frontend/dist`
5.  **Environment Variables** (Crucial Step):
    *   Click **Show advanced**, then **New Variable**.
    *   **Key**: `VITE_API_URL`
    *   **Value**: Paste your Render Backend URL (e.g., `https://expense-backend.onrender.com`) - **Do NOT add a trailing slash `/`**.
6.  Click **Deploy site**.

## Verification
1.  Open your Netlify URL.
2.  The app should load.
3.  Add an expense. If it works, the Frontend is successfully talking to the Backend!

---

## ⚠️ Important Warning: Data Persistence
Currently, your application saves data **in memory**.
*   **On Localhost**: Data is lost when you stop the python script.
*   **On Render**: Data is lost whenever the server restarts or "sleeps" (which happens frequently on the free tier).

To make it a real product, you must upgrade `app.py` to use a **Database** (like SQLite or PostgreSQL).
