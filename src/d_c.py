import streamlit as st
from datetime import datetime
import json
import os
import time

# -------------------- CONFIG -------------------- #
st.set_page_config(
    page_title="Autonomous Emergency Command Center",
    page_icon="🚨",
    layout="wide"
)

AUTO_DISPATCH_THRESHOLD = 0.70

# -------------------- STYLING -------------------- #
st.markdown("""
<style>
html, body, [class*="css"]  {
    background-color: #0E1117;
    color: white;
}
.alert {
    padding: 15px;
    border-radius: 10px;
    font-weight: bold;
    text-align: center;
}
.red-alert {
    background-color: #8B0000;
    color: white;
    animation: blinker 1s linear infinite;
}
@keyframes blinker {
  50% { opacity: 0.5; }
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD INCIDENT -------------------- #
def load_incident():
    if os.path.exists("dashboard_state.json"):
        with open("dashboard_state.json", "r") as f:
            return json.load(f)
    return None

incident = load_incident()

# -------------------- HEADER -------------------- #
col1, col2 = st.columns([4,1])
with col1:
    st.markdown("## 🚨 Autonomous Emergency Command Center")
    st.caption("Real-Time AI Incident Detection & Smart Dispatch System")
with col2:
    st.markdown(f"### {datetime.now().strftime('%H:%M:%S')}")
    st.caption("SYSTEM TIME")

st.divider()

# ===================================================== #
# ===================== MAIN LAYOUT ==================== #
# ===================================================== #
left, right = st.columns([2.2,1.2], gap="large")

# ===================================================== #
# ================= LIVE MONITOR ======================= #
# ===================================================== #
with left:
    st.markdown("### 🎥 Live Surveillance Monitor")

    if os.path.exists("latest_video.mp4"):
        st.video("latest_video.mp4")
    elif os.path.exists("latest_collision.jpg"):
        st.image("latest_collision.jpg", width="stretch")
    else:
        st.info("Waiting for camera feed...")

    if incident:
        severity = incident.get("severity", 0)
        if severity >= 0.75:
            st.markdown(
                '<div class="alert red-alert">🚨 CRITICAL INCIDENT DETECTED</div>',
                unsafe_allow_html=True
            )

# ===================================================== #
# ================= INTELLIGENCE PANEL ================= #
# ===================================================== #
with right:

    st.markdown("### 🧠 AI Intelligence Pipeline")

    if incident:
        confidence = float(incident.get("confidence", 0))
        severity = float(incident.get("severity", 0))
        decision = incident.get("decision", "PENDING")
        ai_report = incident.get("ai_report", "")
        det_latency = incident.get("detection_latency", "—")
        val_latency = incident.get("validation_latency", "—")

        # Pipeline stages
        st.markdown("#### 1️⃣ Object Detection")
        st.progress(confidence)
        st.caption(f"Confidence: {confidence*100:.1f}% | Latency: {det_latency}")

        st.markdown("#### 2️⃣ VLM Validation")
        st.progress(severity)
        st.caption(f"Severity Score: {severity*100:.1f}% | Latency: {val_latency}")

        st.markdown("#### 3️⃣ Decision Engine")

        logic_col1, logic_col2 = st.columns(2)

        logic_col1.metric("Confidence", f"{confidence*100:.1f}%")
        logic_col2.metric("Severity", f"{severity*100:.1f}%")

        if decision == "AUTO_DISPATCHED":
            st.success("🚑 Auto Dispatch Triggered")
        elif decision == "REJECTED":
            st.error("❌ Marked as False Positive")
        else:
            st.warning("⏳ Awaiting Decision")

        st.markdown("#### 📝 AI Explanation")
        st.info(ai_report)

    else:
        st.success("System Monitoring — No Active Incident")

st.divider()

# ===================================================== #
# ================= DISPATCH CONTROL =================== #
# ===================================================== #
if incident:

    st.markdown("### 🚑 Smart Dispatch Control")

    colA, colB, colC = st.columns(3)

    with colA:
        if st.button("✅ Confirm Dispatch", use_container_width=True):
            with open("human_confirmed.json", "w") as f:
                json.dump({"action": "confirmed", "time": str(datetime.now())}, f)
            st.success("Dispatch Confirmed")

    with colB:
        if st.button("🛑 Cancel Dispatch", use_container_width=True):
            with open("human_confirmed.json", "w") as f:
                json.dump({"action": "cancelled", "time": str(datetime.now())}, f)
            st.error("Dispatch Cancelled")

    with colC:
        if st.button("⚠️ Escalate Multi-Agency", use_container_width=True):
            with open("human_confirmed.json", "w") as f:
                json.dump({"action": "escalated", "time": str(datetime.now())}, f)
            st.warning("Multi-Agency Escalation Activated")

st.divider()

# ===================================================== #
# ================= INCIDENT METADATA ================== #
# ===================================================== #
if incident:
    st.markdown("### 📊 Incident Metadata")

    meta1, meta2, meta3, meta4 = st.columns(4)

    meta1.metric("Incident ID", incident.get("incident_id", "—"))
    meta2.metric("Department", incident.get("department", "—"))
    meta3.metric("Location", incident.get("location", "—"))
    meta4.metric("Timestamp", incident.get("timestamp", "—"))

st.divider()
st.caption("AI-Powered Emergency Response | Hackathon Demo Version")