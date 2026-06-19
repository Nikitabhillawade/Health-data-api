# 🏥 Healthcare Data Validation & Analytics API

A full-stack machine learning and data engineering application that validates incoming raw medical metrics (Pima Indians Diabetes Dataset), runs real-time automated data cleansing/imputation via a FastAPI backend, and serves a live predictive dashboard using Streamlit.

## ⚙️ Architecture Overview

The system runs a modular, decoupled architecture consisting of three primary operational pillars:

```text
  ┌────────────────┐       HTTP POST Data       ┌─────────────────┐
  │   Streamlit    │ ─────────────────────────> │     FastAPI     │
  │   Dashboard    │ <───────────────────────── │     Backend     │
  └────────────────┘     Cleaned JSON & Preds   └─────────────────┘
                                                         │
                                                         ▼
                                                ┌─────────────────┐
                                                │  Scikit-Learn   │
                                                │  ML Model (.pkl)│
                                                └─────────────────┘