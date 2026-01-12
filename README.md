## Proactive Health Guardian
Hera-Agent is an End-to-End Agentic AI solution designed to close the gap in women's hormonal health. Unlike static tracking apps, Hera-Agent uses a multi-node reasoning graph to monitor vitals, predict hormonal phases, and provide autonomous triage and coaching.

## 🌟 Key Features
Autonomous Phase Prediction: Automatically calculates the current hormonal phase (Menstrual, Follicular, Ovulatory, Luteal) based on historical cycle data.

Proactive Anomaly Detection: Monitors stress levels, sleep patterns, and physical symptoms to identify health "red flags" before they escalate.

Agentic Reasoning (LangGraph): Uses a state-machine architecture to "think" through data points rather than following rigid if-then rules.

Personalized Lifestyle Coaching: Generates phase-specific recommendations for nutrition and exercise using Gemini 2.5 Flash.

Medical Briefing Export: One-click generation of a clinical summary to facilitate data-backed conversations with healthcare providers.

## Tech Stack
Framework: LangGraph (Agentic Orchestration)
Brain: Gemini 2.5 Flash (LLM)
Interface: Streamlit (Frontend Dashboard)
Language: Python 3.11+
Data Handling: Pandas & NumPy

## to run app:
streamlit run app.py

## Dataset Information
This project utilizes a Kaggle Dataset containing anonymized menstrual cycle factors including:

Cycle Metrics: Start dates, cycle length, and period duration.

Vitals & Lifestyle: BMI, Sleep Hours, Stress Levels, and Exercise frequency.

Symptom Logs: Real-time recording of headaches, fatigue, bloating, etc.


# Contributors
- Dhaval Chavda - Backend & Agent Logic
- Devarsh Bhatt - Frontend & UI/UX
