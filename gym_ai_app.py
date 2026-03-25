import streamlit as st
import time

# --- Setup & Configuration ---
st.set_page_config(page_title="Gym AI Tracker Prototype", page_icon="🏋️", layout="wide")

st.title("🏋️ Smart Gym AI: Automated Retention System")
st.markdown("This prototype demonstrates an event-driven AI architecture. It scans user databases, identifies churn risks, and generates hyper-personalized SMS interventions.")

# --- Mock Database ---
# In production, this would be pulled from PostgreSQL or a similar database
users = [
    {"name": "Alex", "goal": "Marathon Prep", "days_missed": 4, "mood": "Fatigued", "status": "Warning"},
    {"name": "Priya", "goal": "Weight Loss", "days_missed": 1, "mood": "Energetic", "status": "Healthy"},
    {"name": "Rahul", "goal": "Muscle Gain", "days_missed": 6, "mood": "Stressed", "status": "Critical"}
]

# --- UI: Dashboard Layout ---
col1, col2 = st.columns([1, 1.5])

with col1:
    st.subheader("📊 Live Member Database")
    for user in users:
        # Determine color based on status
        color = "🟢" if user["status"] == "Healthy" else "🟡" if user["status"] == "Warning" else "🔴"
        
        with st.container(border=True):
            st.markdown(f"**{color} {user['name']}**")
            st.write(f"**Goal:** {user['goal']} | **Mood:** {user['mood']}")
            st.write(f"**Days Since Last Workout:** {user['days_missed']}")

with col2:
    st.subheader("🤖 AI Orchestration Engine")
    st.info("Simulating a backend CRON job that runs daily at 8:00 AM.")
    
    if st.button("▶️ Run Daily AI Engagement Scan", type="primary", use_container_width=True):
        st.divider()
        st.write("🔍 Scanning database for users inactive for > 3 days...")
        
        # Filter logic to find at-risk members
        at_risk_users = [u for u in users if u['days_missed'] >= 3]
        time.sleep(1) # Simulate database query latency
        
        if not at_risk_users:
            st.success("All users are on track today!")
        else:
            for user in at_risk_users:
                st.write(f"⚠️ **Flagged:** {user['name']} ({user['days_missed']} days missed). Pushing context to LLM...")
                
                with st.spinner(f"Generating personalized intervention for {user['name']}..."):
                    time.sleep(1.5) # Simulate API call to LLM
                    
                    # --- AI Logic Simulation ---
                    if user['name'] == "Alex":
                        msg = f"Hey Alex! Coach AI here. I see you're feeling a bit fatigued, and rest is crucial for marathon prep. Since it's been 4 days, how about a very light, easy 2km jog today just to keep the legs moving? You've got this! 👟"
                    else:
                        msg = f"Hi Rahul, checking in. I know work has you stressed, and missing 6 days of lifting is totally understandable. The iron is a great stress reliever though! Can we aim for just a quick 30-min upper body session tonight? 💪"
                    
                    st.success(f"📱 **SMS Dispatched to {user['name']}:**")
                    st.caption(f"_{msg}_")
                st.divider()
