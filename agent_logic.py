import pandas as pd
import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from datetime import datetime


load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY") 
# --- 1. CONFIGURATION ---
# Initialize the LLM (Gemini 1.5 Flash)
# Ensure you have your API Key set in your environment variables
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key="AIzaSyAHv1-wgv-e-gNlkW-H5rbKDr3bkCdLsGM",temperature=0.7)

# --- 2. DEFINE THE AGENT STATE ---
class AgentState(TypedDict):
    user_id: int
    current_phase: str
    vitals_summary: str
    triage_needed: bool
    final_report: str


def phase_predictor_node(state: AgentState):
    """Calculates the current phase based on the last cycle start date."""
    df = pd.read_csv("menstrual_cycle_dataset_with_factors.csv")
    user_data = df[df['User ID'] == state['user_id']].iloc[-1]
    
    start_date = pd.to_datetime(user_data['Cycle Start Date'])
    days_since_start = (datetime.now() - start_date).days
    
    # Simple calculation logic
    if days_since_start <= 5:
        phase = "Menstrual Phase"
    elif days_since_start <= 13:
        phase = "Follicular Phase"
    elif days_since_start <= 15:
        phase = "Ovulatory Phase"
    else:
        phase = "Luteal Phase"
        
    return {"current_phase": phase}







# --- 3. DEFINE THE NODES ---

def analyzer_node(state: AgentState):
    """
    Reads the CSV and detects anomalies based on Stress Level and Sleep.
    """
    try:
        # Load the local dataset
        df = pd.read_csv("menstrual_cycle_dataset_with_factors.csv")
        
        # Filter for the specific user and get the latest entry
        user_rows = df[df['User ID'] == state['user_id']]
        if user_rows.empty:
            return {"vitals_summary": "User not found.", "triage_needed": False}
        
        latest_data = user_rows.iloc[-1]
        
        stress = latest_data['Stress Level']
        sleep = latest_data['Sleep Hours']
        symptoms = latest_data['Symptoms']
        
        summary = (f"User ID {state['user_id']} is experiencing {symptoms}. "
                   f"Stress Level is {stress}/5 and sleep duration was {sleep} hours.")
        
        # PROACTIVE LOGIC: 
        # Anomaly detected if Stress is high (>3) or Sleep is low (<6)
        triage_needed = stress > 3 or sleep < 6
        
        return {"vitals_summary": summary, "triage_needed": triage_needed}
    except Exception as e:
        return {"vitals_summary": f"Error reading data: {str(e)}", "triage_needed": False}

def triage_node(state: AgentState):
    """
    Uses Gemini to reason about the data and provide actionable advice.
    """
    if not state.get("triage_needed"):
        return {"final_report": "Your vitals look great today! Keep up the healthy habits."}

    # Agentic Reasoning via LLM
    prompt = f"""
    You are an AI Health Guardian specialized in women's hormonal health.
    Analyze these latest vitals: {state['vitals_summary']}
    
    Provide:
    1. A short assessment of why these stats might be linked to their hormonal cycle.
    2. One actionable recommendation (e.g., nutrition, hydration, or rest).
    3. A clear signal if they should contact a doctor.
    Keep the response under 100 words.
    """
    
    response = llm.invoke(prompt)
    return {"final_report": response.content}

# --- 4. BUILD THE GRAPH ---
workflow = StateGraph(AgentState)

# Add nodes
workflow.add_node("predictor", phase_predictor_node)
workflow.add_node("analyzer", analyzer_node)
workflow.add_node("triager", triage_node)

# Set up edges
workflow.add_edge(START, "predictor")
workflow.add_edge(START, "analyzer")
workflow.add_edge("analyzer", "triager")
workflow.add_edge("triager", END)



# Compile the brain
hera_brain = workflow.compile()

if __name__ == "__main__":
    try:
        response = llm.invoke("Testing connection. Reply with 'Success!'")
        print(f"Connection Status: {response.content}")
    except Exception as e:
        print(f"Connection Failed: {e}")