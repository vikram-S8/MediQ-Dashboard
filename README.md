# 🏥 AI Powered Hospital Operations Dashboard

A modern, fast, and completely offline Streamlit dashboard for monitoring hospital operations, workloads, and resolution metrics. This application includes a built-in Local AI Engine that generates operational insights instantly without relying on external API keys or cloud services.

## ✨ Features

- **Dashboard Metrics**: Real-time KPI tracking for Total Requests, Pending Cases, Resolved Cases, Average Resolution Time, and Emergency Cases.
- **Operational Analytics**: Interactive visualizations powered by Plotly for:
  - Department Workload Distribution
  - Staff Workload Distribution
  - Case Priority Distribution
  - Hospital Request Peak Hours
  - Average Resolution Time by Department
- **Dataset Overview**: Built-in data viewer to inspect the raw hospital records.
- **Local AI Engine**: Heuristic-based AI parsing that instantly analyzes your data to provide operational insights, bottleneck identification, and Q&A chat capabilities—all running 100% locally.

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.8+ installed. 

### Installation

1. Clone or download this project folder.
2. Navigate to the project directory:
   ```bash
   cd "v:\COMBO FOLDER\PROJECTS\ai_hospital_dashboard"
   ```
3. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Quick Start

If you are on Windows, you can simply run the provided batch file:
```bash
.\run.bat
```

Alternatively, you can run the Streamlit app manually:
```bash
streamlit run app.py
```

The application will automatically open your default web browser and navigate to `http://localhost:8501`.

## 📂 Project Structure

- `app.py`: The main Streamlit dashboard interface and routing.
- `ai_engine.py`: Data processing module to format the hospital dataset into a digestable context summary for the AI.
- `local_ai_client.py`: The custom, offline AI logic engine that parses statistics and answers user queries.
- `gen_data.py`: A utility script to generate realistic mock hospital request data.
- `requirements.txt`: Python package dependencies.
- `data/hospital data.csv`: The underlying dataset powering the dashboard.

## 📊 Generating New Mock Data

If you want to simulate a fresh set of hospital requests, you can run the data generator script:

```bash
python gen_data.py
```

This will overwrite the `data/hospital data.csv` file with 500 new randomized records featuring different distributions, which the dashboard will immediately reflect upon refresh.
