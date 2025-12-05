# AI Coding Helper (FastAPI + Streamlit + Groq)

## Overview
AI Coding Helper is an AI-powered coding assistance tool built using:
- FastAPI for the backend API
- Streamlit for the user interface
- Groq Cloud Llama 3.3 Model for generating intelligent responses

Cursor AI desktop app was not used because:
- It requires a paid subscription
- It does not support folder imports on all systems
Therefore, the project was built manually using a local environment.

## Features
- Ask any coding question and get AI-generated answers
- Lightweight and CPU-friendly (all heavy processing happens on Groq Cloud)
- Clean backend–frontend separation
- Simple and professional architecture

## Installed Tools
To build this AI solution, the following packages were installed:
```
pip install fastapi uvicorn groq python-dotenv
pip install streamlit requests
```
A Python virtual environment (venv) was used to isolate dependencies.

## Architecture
```
User (Browser)
        |
        v
Streamlit Frontend (app.py)
        |
 POST /generate
        v
FastAPI Backend (main.py)
        |
  Groq API Call
        v
Groq Cloud (Llama 3.3)
        |
 AI Response Returned
        v
FastAPI → Streamlit → User
```

## How It Works
1. User enters a coding question in Streamlit  
2. Streamlit sends the question to FastAPI  
3. FastAPI forwards the prompt to Groq’s Llama model  
4. Model generates the coding answer  
5. FastAPI sends the result to Streamlit  
6. Streamlit displays the answer to the user  

## Project Structure
```
cursor-ai/
│── backend/
│   ├── main.py
│   ├── .env
│   ├── requirements.txt
│
│── frontend/
│   ├── app.py
│   ├── requirements.txt
│
└── README.md
```

## Run Instructions

### Start Backend
```
uvicorn main:app --reload
```

### Start Frontend
```
streamlit run app.py
```

This project demonstrates how to construct a complete AI solution using FastAPI, Streamlit, and Groq Cloud without needing Cursor AI.

---
Demo video: [link](https://www.loom.com/share/4c3d60fa7a0942b3bc847a596c5c32ab)