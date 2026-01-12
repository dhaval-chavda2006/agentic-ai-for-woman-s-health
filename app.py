import streamlit as st
import pandas as pd
from agent_logic import hera_brain

st.set_page_config(page_title="Hera-Agent Dashboard", layout="wide")
st.title("## Proactive Health Guardian")

# 1. Sidebar - Data Source
st.sidebar.header("Data Source")
# Fix: Using the correct st.file_uploader command
uploaded_file = st.sidebar.file_uploader("Upload Menstrual Cycle CSV", type="csv")

# Input for User ID context
target_user = st.sidebar.number_input("Enter User ID to Analyze", min_value=1, value=1)

# 2. Main Action
if uploaded_file is not None:
    # Save the file locally so agent_logic.py can read it
    with open("menstrual_cycle_dataset_with_factors.csv", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.sidebar.success("File uploaded successfully!")

    if st.button("Run 3 AM Daily Check"):
        with st.spinner("Analyzing data and reasoning..."):
            # Trigger the Agent with the target User ID
            initial_state = {
                "user_id": target_user, 
                "current_phase": "Calculating...",
                "vitals_summary": "", 
                "triage_needed": False, 
                "final_report": ""
            }
            
            # Run the backend logic
            result = hera_brain.invoke(initial_state)

            #Display the Predicted Phase (Functionality 1)
            st.success(f"### Predicted Phase: {result['current_phase']}")
            
            # 3. UI Display - Agentic Timeline
            st.subheader("Agent Reasoning Timeline")
            st.write(f"**Data Point:** {result['vitals_summary']}")
            
            st.divider()
################################
            st.subheader("Personalized Assessment & Coaching")
            if result['triage_needed']:
                st.warning(result['final_report'])
            else:
                st.info(result['final_report'])
            
            # 6. Action: Export Report
            st.download_button(
                label="Download Medical Briefing for Doctor",
                data=result['final_report'],
                file_name=f"Hera_Report_User_{target_user}_{result['current_phase']}.txt",
                mime="text/plain"
            )
            
            # 4. Final Output
            st.subheader("Agent Conclusion")
            if result['triage_needed']:
                st.warning(result['final_report'])
            else:
                st.success(result['final_report'])
else:
    st.info("Please upload your Kaggle CSV file in the sidebar to begin.")