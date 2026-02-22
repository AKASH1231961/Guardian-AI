
# import streamlit as st
# from datetime import datetime
# import time
# import json
# import os

# os.makedirs("rejected_piece", exist_ok=True)
# # --- Page Configuration ---
# st.set_page_config(
#     page_title="AI Camera IR Dashboard",
#     page_icon="🧿",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # --- Auto Refresh Every 5 Seconds ---
# st.markdown("<meta http-equiv='refresh' content='5'>", unsafe_allow_html=False)

# # --- Load Incident From logic.py ---
# def get_incident_data():
#     if os.path.exists("dashboard_state.json"):
#         with open("dashboard_state.json", "r") as f:
#             return json.load(f)
#     return None

# incident = get_incident_data()

# # --- Premium Custom CSS ---
# st.markdown("""
# <style>
# .block-container {
#     padding-top: 2rem;
#     padding-bottom: 2rem;
# }
# .video-container {
#     border-radius: 12px;
#     overflow: hidden;
#     border: 1px solid rgba(255, 255, 255, 0.1);
#     box-shadow: 0 8px 16px rgba(0, 0, 0, 0.5);
#     background-color: #0e1117;
#     position: relative;
# }
# .live-badge {
#     position: absolute;
#     top: 15px;
#     right: 15px;
#     background-color: #ff4b4b;
#     color: white;
#     padding: 4px 12px;
#     border-radius: 20px;
#     font-size: 12px;
#     font-weight: 600;
#     letter-spacing: 1px;
# }
# .alert-card {
#     background: linear-gradient(145deg, rgba(43, 17, 17, 0.8) 0%, rgba(30, 30, 30, 0.4) 100%);
#     border-left: 5px solid #ff4b4b;
#     padding: 20px;
#     border-radius: 10px;
#     margin-bottom: 20px;
#     box-shadow: 0 4px 15px rgba(0,0,0,0.2);
# }
# </style>
# """, unsafe_allow_html=True)

# # --- Session State ---
# if "alert_confirmed" not in st.session_state:
#     st.session_state.alert_confirmed = False

# # --- Header Section ---
# st.markdown("# 🧿 AI Camera Incident Response")
# st.markdown("Monitor, detect, and respond to traffic anomalies in real-time.")
# st.markdown("---")

# # --- Top Level Metrics ---
# metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
# metric_col1.metric("Active Cameras", "142", "All Online")
# metric_col2.metric("System Status", "Optimal", "Latency < 20ms")
# metric_col3.metric("Incidents Today", "Live")
# metric_col4.metric("Emergency Grid", "Connected")
# st.markdown("<br>", unsafe_allow_html=True)

# # --- Layout ---
# left_col, right_col = st.columns([1.2, 2.5], gap="large")

# # ================= LEFT SIDE =================
# # with left_col:
# #     st.markdown("### ⚠️ Active Incident")

# #     if incident:

# #         dept = incident.get("department", "Unknown")
# #         confidence = incident.get("confidence", 0)
# #         summary = incident.get("summary", "")
# #         timestamp = incident.get("timestamp", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

# #         # Dynamic styling
# #         if "FIRE" in dept.upper():
# #             border_color = "#ff4b4b"
# #             severity_text = "🔥 Fire & Rescue Intervention Required"
# #         elif "HEALTH" in dept.upper():
# #             border_color = "#ff9900"
# #             severity_text = "🏥 Medical Emergency Response Required"
# #         else:
# #             border_color = "#00cc66"
# #             severity_text = "No Escalation Required"

# #         st.markdown(f"""
# #         <div class="alert-card" style="border-left: 5px solid {border_color};">
# #             <h3 style="color: {border_color}; margin-top: 0;">🚨 {dept}</h3>
# #             <p><strong>Location:</strong> NH 66, Sector 12 - Highway Camera 04</p>
# #             <p><strong>Time:</strong> {timestamp}</p>
# #             <p><strong>Confidence:</strong> {round(confidence*100,2)}%</p>
# #             <p><strong>AI Summary:</strong> {summary}</p>
# #         </div>
# #         """, unsafe_allow_html=True)

# #         st.error(f"**Severity:** {severity_text}", icon="🚨")

# #     else:
# #         st.success("✔ No Active Incidents")

# #     st.markdown("<br>")

 
# #     if not st.session_state.alert_confirmed:

# #         btn_col1, btn_col2 = st.columns(2)

# #         # ---------------- CONFIRM BUTTON ----------------
# #         with btn_col1:
# #             if st.button("🚨 CONFIRM & DISPATCH SERVICES", use_container_width=True, type="primary"):

# #                 progress_text = "Establishing secure connection to emergency grid..."
# #                 my_bar = st.progress(0, text=progress_text)

# #                 for percent_complete in range(100):
# #                     time.sleep(0.01)
# #                     my_bar.progress(percent_complete + 1, text=progress_text)

# #                 my_bar.empty()
# #                 st.session_state.alert_confirmed = True
# #                 st.toast("Emergency services successfully dispatched!", icon="✅")
# #                 st.rerun()

  
# #         with btn_col2:
# #             if st.button("❌ REJECT INCIDENT", use_container_width=True):

# #                 progress_text = "Archiving rejected incident..."
# #                 my_bar = st.progress(0, text=progress_text)

# #                 for percent_complete in range(100):
# #                     time.sleep(0.01)

# #                     if percent_complete == 40:
# #                         my_bar.progress(percent_complete, text="Moving image to rejected archive...")
# #                     elif percent_complete == 75:
# #                         my_bar.progress(percent_complete, text="Clearing dashboard state...")
# #                     else:
# #                         my_bar.progress(percent_complete + 1, text=progress_text)

# #                 # ---------------- MOVE IMAGE ----------------
# #                 if os.path.exists("latest_collision.jpg"):
# #                     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
# #                     new_name = f"rejected_piece/rejected_{timestamp}.jpg"
# #                     os.rename("latest_collision.jpg", new_name)

# #                 # ---------------- CLEAR STATE ----------------
# #                 if os.path.exists("dashboard_state.json"):
# #                     os.remove("dashboard_state.json")

# #                 my_bar.empty()
# #                 st.toast("Incident rejected and archived successfully.", icon="🗂️")

# #                 st.rerun()
# #     else:
# #         st.success("✔ Incident Acknowledged & Units Dispatched")
# #         st.info("📡 **Live Dispatch Status:**")
# #         st.checkbox("Fire Force Unit 04 (ETA: 4 mins)", value=True, disabled=True)
# #         st.checkbox("Highway Patrol - Car 12 (ETA: 2 mins)", value=True, disabled=True)
# #         st.checkbox("Paramedic Unit A (ETA: 6 mins)", value=True, disabled=True)

# #         if st.button("Reset Dashboard (Demo)", use_container_width=True):
# #             st.session_state.alert_confirmed = False
# #             st.rerun()

# # ================= LEFT SIDE =================
# # ================= LEFT SIDE =================
# with left_col:
#     st.markdown("### 🤖 Autonomous Incident Response")

#     if incident:
#         dept = incident.get("department", "Unknown")
#         confidence = incident.get("confidence", 0)
#         report_text = incident.get("ai_report", "No report available") 
#         timestamp = incident.get("last_incident_time", datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

#         # Define Threshold for Auto-Dispatch
#         AUTO_DISPATCH_THRESHOLD = 0.70 # 70% Confidence
        
#         # Determine Units based on Dept
#         if "FIRE" in dept.upper():
#             border_color = "#ff4b4b"
#             units = [{"name": "Fire Force Engine 04", "eta": "3 mins"}, {"name": "Rescue Team", "eta": "5 mins"}]
#         elif "HEALTH" in dept.upper():
#             border_color = "#ff9900"
#             units = [{"name": "Ambulance ALS-1", "eta": "4 mins"}, {"name": "Trauma Van", "eta": "6 mins"}]
#         else:
#             border_color = "#00cc66"
#             units = [{"name": "Highway Patrol Car 12", "eta": "8 mins"}]

#         # --- AUTO-DISPATCH TRIGGER ---
#         # If confidence is high and we haven't acknowledged it yet, trigger auto-dispatch
#         if confidence >= AUTO_DISPATCH_THRESHOLD and not st.session_state.alert_confirmed:
#             st.session_state.alert_confirmed = True
#             st.toast(f"⚡ AUTO-DISPATCH ACTIVATED: {dept} units en route.", icon="🚀")
            
#             # Create the signal for logic.py automatically
#             with open("human_confirmed.json", "w") as f:
#                 json.dump({"status": "auto_confirmed", "confidence": confidence}, f)

#         # Alert Card UI
#         st.markdown(f"""
#         <div class="alert-card" style="border-left: 5px solid {border_color};">
#             <h3 style="color: {border_color}; margin-top: 0;">🚨 {dept}</h3>
#             <p style="color: #ff4b4b; font-weight: bold;">⚡ STATUS: AUTONOMOUS DISPATCH ACTIVE</p>
#             <p><strong>Confidence Score:</strong> {round(confidence*100,2)}%</p>
#             <p><strong>AI Summary:</strong> {report_text}</p>
#         </div>
#         """, unsafe_allow_html=True)

#         # --- LIVE TRACKING VIEW ---
#         st.success(f"✔ Units Automatically Dispatched")
#         st.info(f"📡 **Live {dept} Tracking:**")
#         for unit in units:
#             st.checkbox(f"{unit['name']} (En Route - ETA: {unit['eta']})", value=True, disabled=True, key=f"auto_{unit['name']}")

#         st.markdown("---")
        
#         # The Human now only intervenes to REJECT or RESET
#         col_a, col_b = st.columns(2)
#         with col_a:
#             if st.button("🛑 RECALL UNITS (False Alarm)", use_container_width=True):
#                 # Move to rejected_piece because AI was wrong
#                 if os.path.exists("latest_collision.jpg"):
#                     os.rename("latest_collision.jpg", f"rejected_piece/false_positive_{datetime.now().strftime('%H%M%S')}.jpg")
#                 if os.path.exists("dashboard_state.json"):
#                     os.remove("dashboard_state.json")
#                 st.session_state.alert_confirmed = False
#                 st.rerun()
#         with col_b:
#             if st.button("Clear & Reset", use_container_width=True):
#                 if os.path.exists("dashboard_state.json"):
#                     os.remove("dashboard_state.json")
#                 st.session_state.alert_confirmed = False
#                 st.rerun()

#     else:
#         st.success("✔ System Standby - Scanning for Anomalies")
# # ================= RIGHT SIDE =================
# with right_col:
#     st.markdown("### 🎥 Live AI Camera Feed")

#     col1, col2 = st.columns(2)

#     # ------------------- LIVE YOLO VIDEO -------------------
#     with col1:
#         st.markdown("#### 🧿 LIVE YOLO DETECTION")

#         video_placeholder = st.empty()

#         if os.path.exists("live_frame.jpg"):
#             video_placeholder.video(r"C:\Users\akash\OneDrive\Desktop\Guardian\assets\videoplayback.1771582809422.publer.com.mp4", width=500)
#         else:
#             st.warning("Live feed not available.")

#     # ------------------- COLLISION SNAPSHOT -------------------
#     with col2:
#         st.markdown("#### 🚨 Collision Snapshot")

#         if os.path.exists("latest_collision.jpg"):
#             st.image("latest_collision.jpg", width=500)
#         else:
#             st.info("No collision detected yet.")



# import streamlit as st
# from datetime import datetime
# import time
# import json
# import os
# from typing import Optional
# import random

# st.set_page_config(
#     page_title="Autonomous Dispatch Command",
#     page_icon="🛡️",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# st.markdown("""
# <style>
#     * {
#         margin: 0;
#         padding: 0;
#     }

#     body, .main, .block-container {
#         background-color: #0B0F14 !important;
#         color: #E6EDF3 !important;
#         font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
#     }

#     .main {
#         background: linear-gradient(135deg, #0B0F14 0%, #0E1117 100%);
#         overflow-x: hidden;
#     }

#     .block-container {
#         padding-top: 2rem;
#         padding-bottom: 2rem;
#         padding-left: 2rem;
#         padding-right: 2rem;
#     }

#     /* Glass Panel Effect */
#     .glass-panel {
#         background: rgba(17, 24, 38, 0.6);
#         backdrop-filter: blur(12px);
#         border: 1px solid rgba(0, 255, 170, 0.15);
#         border-radius: 12px;
#         padding: 1.5rem;
#         box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.05);
#     }

#     /* Neon Glow Effects */
#     .neon-fire {
#         border-left: 4px solid #FF3B3B !important;
#         box-shadow: 0 0 20px rgba(255, 59, 59, 0.2) !important;
#     }

#     .neon-medical {
#         border-left: 4px solid #FF9F1C !important;
#         box-shadow: 0 0 20px rgba(255, 159, 28, 0.2) !important;
#     }

#     .neon-police {
#         border-left: 4px solid #00D4FF !important;
#         box-shadow: 0 0 20px rgba(0, 212, 255, 0.2) !important;
#     }

#     /* Metric Cards */
#     .metric-card {
#         background: rgba(17, 24, 38, 0.6);
#         border: 1px solid rgba(255, 255, 255, 0.05);
#         border-radius: 10px;
#         padding: 1.25rem;
#         transition: all 0.3s ease;
#     }

#     .metric-card:hover {
#         border-color: rgba(0, 255, 170, 0.3);
#         box-shadow: 0 0 20px rgba(0, 255, 170, 0.1);
#     }

#     /* Grid Overlay */
#     .grid-bg {
#         position: fixed;
#         top: 0;
#         left: 0;
#         width: 100%;
#         height: 100%;
#         background-image:
#             linear-gradient(rgba(0, 255, 170, 0.03) 1px, transparent 1px),
#             linear-gradient(90deg, rgba(0, 255, 170, 0.03) 1px, transparent 1px);
#         background-size: 50px 50px;
#         pointer-events: none;
#         z-index: 0;
#     }

#     /* Header Styling */
#     h1, h2, h3 {
#         color: #E6EDF3 !important;
#         letter-spacing: 0.05em;
#         font-weight: 700;
#     }

#     /* Status Badge */
#     .status-badge {
#         display: inline-block;
#         background: #FF3B3B;
#         color: white;
#         padding: 0.25rem 0.75rem;
#         border-radius: 9999px;
#         font-size: 0.75rem;
#         font-weight: 600;
#         letter-spacing: 0.05em;
#     }

#     .status-active {
#         background: #00FF88;
#         color: #0B0F14;
#     }

#     .status-standby {
#         background: rgba(139, 148, 158, 0.3);
#         color: #8B949E;
#     }

#     /* Streamlit Customization */
#     .stButton > button {
#         background: transparent;
#         border: 1px solid rgba(255, 255, 255, 0.1);
#         color: #E6EDF3;
#         font-weight: 600;
#         padding: 0.5rem 1rem;
#         border-radius: 8px;
#         transition: all 0.3s ease;
#         text-transform: uppercase;
#         font-size: 0.85rem;
#         letter-spacing: 0.05em;
#     }

#     .stButton > button:hover {
#         border-color: rgba(0, 255, 170, 0.3);
#         background: rgba(0, 255, 170, 0.05);
#     }

#     .stButton.fire > button {
#         border-color: #FF3B3B;
#         color: #FF3B3B;
#     }

#     .stButton.fire > button:hover {
#         background: rgba(255, 59, 59, 0.1);
#     }

#     /* Divider */
#     hr {
#         border: 0;
#         height: 1px;
#         background: linear-gradient(90deg, transparent, rgba(0, 255, 170, 0.15), transparent);
#     }

#     /* Alert Boxes */
#     .stAlert {
#         background: transparent !important;
#         border-left: 4px solid !important;
#         border-radius: 8px;
#         padding: 1rem !important;
#     }

#     /* Success */
#     .stSuccess {
#         border-left-color: #00FF88 !important;
#         background: rgba(0, 255, 136, 0.1) !important;
#     }

#     /* Warning */
#     .stWarning {
#         border-left-color: #FF9F1C !important;
#         background: rgba(255, 159, 28, 0.1) !important;
#     }

#     /* Error */
#     .stError {
#         border-left-color: #FF3B3B !important;
#         background: rgba(255, 59, 59, 0.1) !important;
#     }

#     /* Info */
#     .stInfo {
#         border-left-color: #00D4FF !important;
#         background: rgba(0, 212, 255, 0.1) !important;
#     }

#     .stMarkdown {
#         color: #E6EDF3 !important;
#     }

#     /* Scrollbar */
#     ::-webkit-scrollbar {
#         width: 8px;
#     }

#     ::-webkit-scrollbar-track {
#         background: #0B0F14;
#     }

#     ::-webkit-scrollbar-thumb {
#         background: rgba(0, 255, 170, 0.2);
#         border-radius: 4px;
#     }

#     ::-webkit-scrollbar-thumb:hover {
#         background: rgba(0, 255, 170, 0.4);
#     }
# </style>
# """, unsafe_allow_html=True)

# def get_incident_data() -> Optional[dict]:
#     """Load incident from dashboard_state.json"""
#     if os.path.exists("dashboard_state.json"):
#         with open("dashboard_state.json", "r") as f:
#             return json.load(f)
#     return None

# def save_confirmation(status: str, confidence: float):
#     """Save human confirmation or auto-dispatch signal"""
#     with open("human_confirmed.json", "w") as f:
#         json.dump({"status": status, "confidence": confidence}, f)

# def archive_incident(incident_type: str = "false_positive"):
#     """Archive incident to rejected folder"""
#     os.makedirs("rejected_piece", exist_ok=True)
#     if os.path.exists("latest_collision.jpg"):
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         new_name = f"rejected_piece/{incident_type}_{timestamp}.jpg"
#         os.rename("latest_collision.jpg", new_name)

# def clear_incident_state():
#     """Clear incident state"""
#     if os.path.exists("dashboard_state.json"):
#         os.remove("dashboard_state.json")
#     if os.path.exists("human_confirmed.json"):
#         os.remove("human_confirmed.json")

# if "auto_dispatch_active" not in st.session_state:
#     st.session_state.auto_dispatch_active = False
# if "confirmation_time" not in st.session_state:
#     st.session_state.confirmation_time = None

# incident = get_incident_data()

# col_header1, col_header2, col_header3 = st.columns([2, 2, 1])

# with col_header1:
#     st.markdown("### 🛡️ AUTONOMOUS DISPATCH COMMAND")
#     st.markdown("*AI-Powered Emergency Response Intelligence Grid*")

# with col_header3:
#     current_time = datetime.now()
#     st.markdown(f"**{current_time.strftime('%H:%M:%S')}**")
#     st.markdown("<small style='color: #8B949E;'>SYSTEM TIME</small>", unsafe_allow_html=True)

# st.markdown("---")

# col_m1, col_m2, col_m3, col_m4 = st.columns(4)

# with col_m1:
#     st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#     st.markdown("**Active Sensors**")
#     st.markdown("### 142")
#     st.markdown("<small style='color: #8B949E;'>All Online</small>", unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)

# with col_m2:
#     st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#     st.markdown("**AI Status**")
#     st.markdown("### Optimal")
#     st.markdown("<small style='color: #8B949E;'><20ms Latency</small>", unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)

# with col_m3:
#     st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#     st.markdown("**Auto-Dispatch**")
#     status_text = "ACTIVE" if st.session_state.auto_dispatch_active else "STANDBY"
#     status_color = "#FF3B3B" if st.session_state.auto_dispatch_active else "#8B949E"
#     st.markdown(f"### <span style='color: {status_color};'>{status_text}</span>", unsafe_allow_html=True)
#     status_detail = "Units Deployed" if st.session_state.auto_dispatch_active else "Monitoring"
#     st.markdown(f"<small style='color: #8B949E;'>{status_detail}</small>", unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)

# with col_m4:
#     st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#     st.markdown("**Emergency Grid**")
#     st.markdown("### Connected")
#     st.markdown("<small style='color: #8B949E;'>Secure Channel</small>", unsafe_allow_html=True)
#     st.markdown('</div>', unsafe_allow_html=True)

# st.markdown("<br>", unsafe_allow_html=True)

# left_col, right_col = st.columns([1.2, 2.5], gap="large")

# with left_col:
#     st.markdown("### 🤖 AI THREAT ASSESSMENT")

#     if incident:
#         dept = incident.get("department", "Unknown")
#         confidence = incident.get("confidence", 0)
#         ai_report = incident.get("ai_report", "No report available")

#         AUTO_DISPATCH_THRESHOLD = 0.70

#         if "FIRE" in dept.upper():
#             border_class = "neon-fire"
#             color = "#FF3B3B"
#             units = [
#                 {"name": "Fire Engine Unit 04", "eta": "3 mins", "color": "#FF3B3B"},
#                 {"name": "Rescue Team Alpha", "eta": "5 mins", "color": "#FF3B3B"},
#                 {"name": "Ambulance ALS-1", "eta": "4 mins", "color": "#FF9F1C"}
#             ]
#         elif "HEALTH" in dept.upper():
#             border_class = "neon-medical"
#             color = "#FF9F1C"
#             units = [
#                 {"name": "Ambulance ALS-1", "eta": "4 mins", "color": "#FF9F1C"},
#                 {"name": "Trauma Van", "eta": "6 mins", "color": "#FF9F1C"},
#                 {"name": "Mobile ICU", "eta": "8 mins", "color": "#FF9F1C"}
#             ]
#         else:
#             border_class = "neon-police"
#             color = "#00D4FF"
#             units = [
#                 {"name": "Highway Patrol Car 12", "eta": "8 mins", "color": "#00D4FF"},
#                 {"name": "Police Unit 05", "eta": "10 mins", "color": "#00D4FF"}
#             ]

#         if confidence >= AUTO_DISPATCH_THRESHOLD and not st.session_state.auto_dispatch_active:
#             st.session_state.auto_dispatch_active = True
#             st.session_state.confirmation_time = datetime.now()
#             save_confirmation("auto_confirmed", confidence)

#         st.markdown(f'<div class="glass-panel {border_class}">', unsafe_allow_html=True)

#         st.markdown(f"**CLASSIFICATION**")
#         st.markdown(f"<h3 style='color: {color}; margin: 0.5rem 0;'>{dept}</h3>", unsafe_allow_html=True)

#         st.markdown("---")

#         st.markdown("**CONFIDENCE SCORE**")
#         confidence_pct = confidence * 100
#         st.progress(confidence)
#         st.markdown(f"<h3 style='color: #00FF88; margin: 0.5rem 0;'>{confidence_pct:.1f}%</h3>", unsafe_allow_html=True)

#         st.markdown("---")

#         st.markdown("**AI ANALYSIS**")
#         st.markdown(ai_report)

#         st.markdown("</div>", unsafe_allow_html=True)

#         if st.session_state.auto_dispatch_active:
#             st.markdown("<br>", unsafe_allow_html=True)
#             st.success("✓ Units Automatically Dispatched", icon="✓")

#             st.markdown("**📡 LIVE UNIT TRACKING**")
#             for unit in units:
#                 st.markdown(f"""
#                 <div style='display: flex; justify-content: space-between; align-items: center;
#                             padding: 0.75rem; background: rgba(255,255,255,0.02);
#                             border: 1px solid rgba(255,255,255,0.05); border-radius: 6px; margin-bottom: 0.5rem;'>
#                     <div style='display: flex; align-items: center; gap: 0.5rem;'>
#                         <span style='width: 6px; height: 6px; border-radius: 50%; background: {unit["color"]};'></span>
#                         <span>{unit["name"]}</span>
#                     </div>
#                     <span style='font-size: 0.85rem; color: #8B949E; font-family: monospace;'>ETA {unit["eta"]}</span>
#                 </div>
#                 """, unsafe_allow_html=True)

#             st.markdown("---")

#             btn_col1, btn_col2 = st.columns(2)
#             with btn_col1:
#                 if st.button("🛑 RECALL UNITS", use_container_width=True, key="recall"):
#                     archive_incident("false_positive")
#                     clear_incident_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.rerun()

#             with btn_col2:
#                 if st.button("RESET SYSTEM", use_container_width=True, key="reset"):
#                     clear_incident_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.rerun()
#         else:
#             st.info("Awaiting human intervention...")

#     else:
#         st.success("✓ System Standby - Scanning for Anomalies", icon="✓")

# with right_col:
#     st.markdown("### 🎥 LIVE SURVEILLANCE FEEDS")

#     feed_col1, feed_col2 = st.columns(2)

#     with feed_col1:
#         st.markdown("#### YOLO DETECTION FEED")
#         st.markdown("*NH-66 Sector 12*")
#         if os.path.exists("latest_collision.jpg"):
#             st.image("latest_collision.jpg", width=500)
#         else:
#             st.markdown("""
#             <div style='aspect-ratio: 16/9; background: linear-gradient(135deg, #0E1117 0%, #1a1f2e 100%);
#                         border-radius: 8px; border: 1px solid rgba(255,255,255,0.1);
#                         display: flex; align-items: center; justify-content: center; color: #8B949E;'>
#                 <div style='text-align: center;'>
#                     <div style='font-size: 3rem; margin-bottom: 1rem;'>👁️</div>
#                     <div>Awaiting feed input...</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#     with feed_col2:
#         st.markdown("#### INCIDENT SNAPSHOT")
#         st.markdown("*Camera 04 - Highway*")
#         if os.path.exists("latest_collision.jpg"):
#             st.image("latest_collision.jpg", width=500)
#             st.markdown('<span class="status-badge">ALERT</span>', unsafe_allow_html=True)
#         else:
#             st.markdown("""
#             <div style='aspect-ratio: 16/9; background: linear-gradient(135deg, #0E1117 0%, #1a1f2e 100%);
#                         border-radius: 8px; border: 1px solid rgba(255,255,255,0.1);
#                         display: flex; align-items: center; justify-content: center; color: #8B949E;'>
#                 <div style='text-align: center;'>
#                     <div style='font-size: 3rem; margin-bottom: 1rem;'>📸</div>
#                     <div>No incident detected</div>
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)

#     st.markdown("---")

#     st.markdown("#### SYSTEM STATUS")
#     status_col1, status_col2, status_col3 = st.columns(3)

#     with status_col1:
#         st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#         st.markdown("**Detection Engine**")
#         st.markdown("### 98.2%")
#         st.markdown("<small style='color: #00FF88;'>Active</small>", unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     with status_col2:
#         st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#         st.markdown("**VLM Validation**")
#         st.markdown("### 87%")
#         st.markdown("<small style='color: #00D4FF;'>Processing</small>", unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

#     with status_col3:
#         st.markdown('<div class="metric-card">', unsafe_allow_html=True)
#         st.markdown("**Dispatch Queue**")
#         st.markdown("### 3 Units")
#         st.markdown("<small style='color: #FF9F1C;'>Ready</small>", unsafe_allow_html=True)
#         st.markdown('</div>', unsafe_allow_html=True)

# st.markdown("---")

# footer_col1, footer_col2, footer_col3 = st.columns(3)

# with footer_col1:
#     st.markdown("**System Authority**")
#     st.markdown("*Autonomous Decision Engine v4.2*")

# with footer_col2:
#     st.markdown("**Mode**")
#     st.markdown("*AI-First | Human Override Only*")

# with footer_col3:
#     st.markdown("**Status**")
#     st.markdown("*Ready for deployment*")

# # streamlit==1.28.1
# # python-dotenv==1.0.0

# import streamlit as st
# from datetime import datetime
# import json
# import os
# from typing import Optional

# # -------------------- PAGE CONFIG -------------------- #
# st.set_page_config(
#     page_title="Autonomous Dispatch Command",
#     page_icon="🛡️",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # -------------------- SESSION STATE -------------------- #
# if "auto_dispatch_active" not in st.session_state:
#     st.session_state.auto_dispatch_active = False

# if "incident_id" not in st.session_state:
#     st.session_state.incident_id = None

# # -------------------- FILE HELPERS -------------------- #
# def get_incident_data() -> Optional[dict]:
#     if os.path.exists("dashboard_state.json"):
#         with open("dashboard_state.json", "r") as f:
#             return json.load(f)
#     return None

# def save_confirmation(status: str, confidence: float):
#     with open("human_confirmed.json", "w") as f:
#         json.dump({"status": status, "confidence": confidence}, f)

# def archive_incident(tag: str = "false_positive"):
#     os.makedirs("rejected_piece", exist_ok=True)
#     if os.path.exists("latest_collision.jpg"):
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         os.rename(
#             "latest_collision.jpg",
#             f"rejected_piece/{tag}_{timestamp}.jpg"
#         )

# def clear_state():
#     for file in ["dashboard_state.json", "human_confirmed.json"]:
#         if os.path.exists(file):
#             os.remove(file)

# # -------------------- LOAD INCIDENT -------------------- #
# incident = get_incident_data()

# # Prevent repeated auto-trigger for same incident
# current_incident_id = None
# if incident:
#     current_incident_id = incident.get("last_incident_time")

# if current_incident_id != st.session_state.incident_id:
#     st.session_state.auto_dispatch_active = False
#     st.session_state.incident_id = current_incident_id

# # -------------------- HEADER -------------------- #
# col1, col2 = st.columns([4, 1])

# with col1:
#     st.markdown("### 🛡️ AUTONOMOUS DISPATCH COMMAND")
#     st.caption("AI-Powered Emergency Response Intelligence Grid")

# with col2:
#     st.markdown(f"**{datetime.now().strftime('%H:%M:%S')}**")
#     st.caption("SYSTEM TIME")

# st.divider()

# # -------------------- METRICS -------------------- #
# m1, m2, m3, m4 = st.columns(4)

# m1.metric("Active Sensors", "142", "All Online")
# m2.metric("AI Latency", "<20ms", "Optimal")
# m3.metric("Dispatch Mode",
#           "ACTIVE" if st.session_state.auto_dispatch_active else "STANDBY")
# m4.metric("Emergency Grid", "Connected")

# st.markdown("<br>", unsafe_allow_html=True)

# # -------------------- MAIN LAYOUT -------------------- #
# left_col, right_col = st.columns([1.2, 2.5], gap="large")

# # ================= LEFT SIDE ================= #
# with left_col:
#     st.markdown("### 🤖 AI Threat Assessment")

#     if incident:
#         dept = incident.get("department", "Unknown")
#         confidence = float(incident.get("confidence", 0))
#         ai_report = incident.get("ai_report", "No report available")

#         AUTO_DISPATCH_THRESHOLD = 0.70

#         # Unit mapping
#         units_map = {
#             "FIRE": [
#                 "Fire Engine 04 (ETA 3m)",
#                 "Rescue Team Alpha (ETA 5m)",
#                 "Ambulance ALS-1 (ETA 4m)"
#             ],
#             "HEALTH": [
#                 "Ambulance ALS-1 (ETA 4m)",
#                 "Trauma Van (ETA 6m)",
#                 "Mobile ICU (ETA 8m)"
#             ],
#             "POLICE": [
#                 "Highway Patrol 12 (ETA 8m)",
#                 "Police Unit 05 (ETA 10m)"
#             ]
#         }

#         detected_type = "POLICE"
#         for key in units_map:
#             if key in dept.upper():
#                 detected_type = key
#                 break

#         # ---------------- AUTO DISPATCH ---------------- #
#         if (
#             confidence >= AUTO_DISPATCH_THRESHOLD
#             and not st.session_state.auto_dispatch_active
#         ):
#             st.session_state.auto_dispatch_active = True
#             save_confirmation("auto_confirmed", confidence)

#         # ---------------- UI CARD ---------------- #
#         st.markdown("#### Classification")
#         st.markdown(f"### {dept}")

#         st.markdown("#### Confidence Score")
#         st.progress(confidence)
#         st.markdown(f"**{confidence * 100:.2f}%**")

#         st.markdown("#### AI Analysis")
#         st.info(ai_report)

#         # ---------------- DISPATCH ACTIVE ---------------- #
#         if st.session_state.auto_dispatch_active:
#             st.success("Units Automatically Dispatched")

#             st.markdown("#### 📡 Live Unit Tracking")
#             for unit in units_map[detected_type]:
#                 st.write(f"• {unit}")

#             colA, colB = st.columns(2)

#             with colA:
#                 if st.button("🛑 RECALL UNITS", use_container_width=True):
#                     archive_incident("false_positive")
#                     clear_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.rerun()

#             with colB:
#                 if st.button("RESET SYSTEM", use_container_width=True):
#                     clear_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.rerun()

#         else:
#             st.warning("Awaiting validation threshold...")

#     else:
#         st.success("System Standby - Scanning for Anomalies")

# # ================= RIGHT SIDE ================= #
# with right_col:
#     st.markdown("### 🎥 Live Surveillance Feeds")

#     col1, col2 = st.columns(2)

#     with col1:
#         st.markdown("#### YOLO Detection Feed")
#         if os.path.exists("latest_collision.jpg"):
#             # st.image("latest_collision.jpg", use_column_width=True)
#             st.image("latest_collision.jpg", width="stretch")
#         else:
#             st.info("Awaiting feed input...")

#     with col2:
#         st.markdown("#### Incident Snapshot")
#         if os.path.exists("latest_collision.jpg"):
#             # st.image("latest_collision.jpg", use_column_width=True)
#             st.image("latest_collision.jpg", width="stretch")
#         else:

#             st.info("No incident detected")

#     st.divider()

#     s1, s2, s3 = st.columns(3)
#     s1.metric("Detection Engine", "98.2%", "Active")
#     s2.metric("VLM Validation", "87%", "Processing")
#     s3.metric("Dispatch Queue", "3 Units", "Ready")

# # -------------------- FOOTER -------------------- #
# st.divider()

# f1, f2, f3 = st.columns(3)
# f1.caption("Autonomous Decision Engine v4.2")
# f2.caption("AI-First | Human Override Only")
# f3.caption("Operational")

# import streamlit as st
# from datetime import datetime, time
# import json
# import os
# from typing import Optional

# # -------------------- PAGE CONFIG -------------------- #
# st.set_page_config(
#     page_title="Autonomous Emergency Command Center",
#     page_icon="🚨",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # -------------------- ADVANCED STYLING -------------------- #
# st.markdown("""
# <style>
# html, body, [class*="css"] {
#     background-color: #0E1117;
#     color: white;
# }
# .stProgress > div > div > div > div {
#     background-color: #00ffaa;
# }
# .block-container {
#     padding-top: 2rem;
# }
# .alert {
#     padding: 15px;
#     border-radius: 8px;
#     text-align: center;
#     font-weight: bold;
# }
# .critical {
#     background-color: #8B0000;
#     animation: blink 1s linear infinite;
# }
# @keyframes blink {
#     50% { opacity: 0.5; }
# }
# </style>
# """, unsafe_allow_html=True)

# # -------------------- SESSION STATE -------------------- #
# if "auto_dispatch_active" not in st.session_state:
#     st.session_state.auto_dispatch_active = False
#     st.session_state.alert_sent = False

# if "incident_id" not in st.session_state:
#     st.session_state.incident_id = None

# # -------------------- FILE HELPERS -------------------- #
# def get_incident_data() -> Optional[dict]:
#     if os.path.exists("dashboard_state.json"):
#         with open("dashboard_state.json", "r") as f:
#             return json.load(f)
#     return None

# def save_confirmation(status: str, confidence: float):
#     with open("human_confirmed.json", "w") as f:
#         json.dump({"status": status, "confidence": confidence}, f)

# def archive_incident(tag: str = "false_positive"):
#     os.makedirs("rejected_piece", exist_ok=True)
#     if os.path.exists("latest_collision.jpg"):
#         timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#         os.rename(
#             "latest_collision.jpg",
#             f"rejected_piece/{tag}_{timestamp}.jpg"
#         )

# def clear_state():
#     for file in ["dashboard_state.json", "human_confirmed.json"]:
#         if os.path.exists(file):
#             os.remove(file)

# # -------------------- LOAD INCIDENT -------------------- #
# incident = get_incident_data()

# current_incident_id = None
# if incident:
#     current_incident_id = incident.get("last_incident_time")

# if current_incident_id != st.session_state.incident_id:
#     st.session_state.auto_dispatch_active = False
#     st.session_state.incident_id = current_incident_id

# # -------------------- HEADER -------------------- #
# col1, col2 = st.columns([4, 1])

# with col1:
#     st.markdown("## 🚨 AUTONOMOUS EMERGENCY COMMAND CENTER")
#     st.caption("Real-Time AI Detection • Smart Dispatch • Human Override")

# with col2:
#     st.markdown(f"### {datetime.now().strftime('%H:%M:%S')}")
#     st.caption("SYSTEM TIME")

# st.divider()

# # -------------------- MAIN LAYOUT -------------------- #
# left_col, right_col = st.columns([1.2, 2.2], gap="large")

# # ===================================================== #
# # ================= LEFT SIDE ========================== #
# # ===================================================== #
# # with left_col:

# #     st.markdown("### 🧠 AI Threat Assessment")

# #     if incident:
# #         dept = incident.get("department", "Unknown")
# #         confidence = float(incident.get("confidence", 0))
# #         raw_severity = incident.get("severity", confidence)

# #         if isinstance(raw_severity, (int, float)):
# #             severity = float(raw_severity)
# #             severity_label = None
# #         elif isinstance(raw_severity, str):
# #             severity_label = raw_severity.upper()
# #             severity_map = {
# #                 "LOW": 0.3,
# #                 "MEDIUM": 0.6,
# #                 "HIGH": 0.75,
# #                 "CRITICAL": 0.9
# #             }
# #             severity = severity_map.get(severity_label, confidence)
# #         else:
# #             severity = confidence
# #             severity_label = None
# #         ai_report = incident.get("ai_report", "No analysis available")
# #         location = incident.get("location", "Unknown")
# #         timestamp = incident.get("timestamp", "—")

# #         AUTO_DISPATCH_THRESHOLD = 0.70

# #         # --------- CRITICAL ALERT --------- #
# #         if severity >= 0.75:
# #             st.markdown(
# #                 '<div class="alert critical">🚨 CRITICAL INCIDENT DETECTED</div>',
# #                 unsafe_allow_html=True
# #             )

# #         # --------- DECISION LOGIC PANEL --------- #
# #         st.markdown("#### 🔍 Decision Engine Transparency")

# #         colA, colB = st.columns(2)
# #         colA.metric("Detection Confidence", f"{confidence*100:.1f}%")
# #         colB.metric("Severity Score", f"{severity*100:.1f}%")

# #         decision_ready = confidence >= AUTO_DISPATCH_THRESHOLD

# #         if decision_ready:
# #             st.success("✔ Threshold Met — Eligible for Auto Dispatch")
# #         else:
# #             st.warning("⏳ Awaiting Threshold")

# #         # --------- AUTO DISPATCH --------- #
# #         if decision_ready and not st.session_state.auto_dispatch_active:
# #             st.session_state.auto_dispatch_active = True
# #             save_confirmation("auto_confirmed", confidence)

# #         st.divider()

# #         # --------- INCIDENT DETAILS --------- #
# #         st.markdown("#### 📌 Incident Details")
# #         st.write(f"**Department:** {dept}")
# #         st.write(f"**Location:** {location}")
# #         st.write(f"**Timestamp:** {timestamp}")

        

# #         st.markdown("#### 📝 AI Explanation")
# #         st.info(ai_report)

# #         # --------- DISPATCH STATUS --------- #
# #         if st.session_state.auto_dispatch_active:

# #             st.success("🚑 Units Dispatched")
# #                         # --------- 5 SECOND ALERT CONFIRMATION --------- #
# #             if "alert_sent" not in st.session_state:
# #                 st.session_state.alert_sent = False

# #             if not st.session_state.alert_sent:

# #                 alert_placeholder = st.empty()
# #                 alert_placeholder.warning("⏳ Sending emergency alert...")

# #                 time.sleep(5)

# #                 if "HEALTH" in dept.upper():
# #                     alert_placeholder.success("✅ Emergency alert passed to the Health Department")
# #                 elif "FIRE" in dept.upper():
# #                     alert_placeholder.success("✅ Emergency alert passed to the Fire Department")
# #                 else:
# #                     alert_placeholder.success("✅ Emergency alert passed to the Concerned Department")

# #                 st.session_state.alert_sent = True

# #             units_map = {
# #                 "FIRE": [
# #                     "🚒 Fire Engine 04 (ETA 3m)",
# #                     "🧯 Rescue Team Alpha (ETA 5m)",
# #                     "🚑 Ambulance ALS-1 (ETA 4m)"
# #                 ],
# #                 "HEALTH": [
# #                     "🚑 Ambulance ALS-1 (ETA 4m)",
# #                     "🏥 Trauma Van (ETA 6m)",
# #                     "🚑 Mobile ICU (ETA 8m)"
# #                 ],
# #                 "POLICE": [
# #                     "🚓 Highway Patrol 12 (ETA 8m)",
# #                     "🚓 Police Unit 05 (ETA 10m)"
# #                 ]
# #             }

# #             detected_type = "POLICE"
# #             for key in units_map:
# #                 if key in dept.upper():
# #                     detected_type = key
# #                     break

# #             for unit in units_map[detected_type]:
# #                 st.write(f"• {unit}")

# #             colX, colY = st.columns(2)

# #             with colX:
# #                 if st.button("🛑 Recall Units", width='stretch'):
# #                     archive_incident("false_positive")
# #                     clear_state()
# #                     st.session_state.auto_dispatch_active = False
# #                     st.rerun()

# #             with colY:
# #                 if st.button("🔄 Reset System", width='stretch'):
# #                     clear_state()
# #                     st.session_state.auto_dispatch_active = False
# #                     st.rerun()

# #     else:
# #         st.success("System Standby — Monitoring All Active Feeds")
# with left_col:

#     st.markdown("### 🧠 AI Threat Assessment")

#     if incident:

#         dept = incident.get("department", "Unknown")
#         confidence = float(incident.get("confidence", 0))
#         raw_severity = incident.get("severity", confidence)

#         # ---------------- SEVERITY HANDLING ---------------- #
#         if isinstance(raw_severity, (int, float)):
#             severity = float(raw_severity)
#             severity_label = None
#         elif isinstance(raw_severity, str):
#             severity_label = raw_severity.upper()
#             severity_map = {
#                 "LOW": 0.3,
#                 "MEDIUM": 0.6,
#                 "HIGH": 0.75,
#                 "CRITICAL": 0.9
#             }
#             severity = severity_map.get(severity_label, confidence)
#         else:
#             severity = confidence
#             severity_label = None

#         ai_report = incident.get("ai_report", "No analysis available")
#         location = incident.get("location", "Unknown")
#         timestamp = incident.get("timestamp", "—")

#         AUTO_DISPATCH_THRESHOLD = 0.70

#         # ===================================================== #
#         # ================= KILL SWITCH ======================== #
#         # ===================================================== #

#         st.markdown("#### 🛑 Emergency Override Panel")

#         colKill, colResetKill = st.columns(2)

#         with colKill:
#             if st.button("🚫 CANCEL DISPATCH REQUEST", use_container_width=True):
#                 st.session_state.dispatch_cancelled = True
#                 st.session_state.auto_dispatch_active = False
#                 st.session_state.alert_sent = False
#                 st.error("🚨 DISPATCH CANCELLED — Kill Switch Activated")

#         with colResetKill:
#             if st.button("🔄 Restore Dispatch System", use_container_width=True):
#                 st.session_state.dispatch_cancelled = False
#                 st.success("✅ Dispatch System Restored")

#         st.divider()

#         # ===================================================== #
#         # ================= CRITICAL ALERT ===================== #
#         # ===================================================== #

#         if severity >= 0.75:
#             st.markdown(
#                 '<div class="alert critical">🚨 CRITICAL INCIDENT DETECTED</div>',
#                 unsafe_allow_html=True
#             )

#         # ===================================================== #
#         # ================= DECISION ENGINE ==================== #
#         # ===================================================== #

#         st.markdown("#### 🔍 Decision Engine Transparency")

#         colA, colB = st.columns(2)
#         colA.metric("Detection Confidence", f"{confidence*100:.1f}%")
#         colB.metric("Severity Score", f"{severity*100:.1f}%")

#         decision_ready = confidence >= AUTO_DISPATCH_THRESHOLD

#         if st.session_state.dispatch_cancelled:
#             st.error("🛑 Dispatch Blocked by Human Override")
#         elif decision_ready:
#             st.success("✔ Threshold Met — Eligible for Auto Dispatch")
#         else:
#             st.warning("⏳ Awaiting Threshold")

#         # ===================================================== #
#         # ================= AUTO DISPATCH ====================== #
#         # ===================================================== #

#         if (
#             decision_ready
#             and not st.session_state.auto_dispatch_active
#             and not st.session_state.dispatch_cancelled
#         ):
#             st.session_state.auto_dispatch_active = True
#             save_confirmation("auto_confirmed", confidence)

#         st.divider()

#         # ===================================================== #
#         # ================= INCIDENT DETAILS =================== #
#         # ===================================================== #

#         st.markdown("#### 📌 Incident Details")
#         st.write(f"**Department:** {dept}")
#         st.write(f"**Location:** {location}")
#         st.write(f"**Timestamp:** {timestamp}")

#         st.markdown("#### 📝 AI Explanation")
#         st.info(ai_report)

#         # ===================================================== #
#         # ================= DISPATCH STATUS ==================== #
#         # ===================================================== #

#         if (
#             st.session_state.auto_dispatch_active
#             and not st.session_state.dispatch_cancelled
#         ):

#             st.success("🚑 Units Dispatched")

#             if not st.session_state.alert_sent:

#                 alert_placeholder = st.empty()
#                 alert_placeholder.warning("⏳ Sending emergency alert...")

#                 time.sleep(5)

#                 if "HEALTH" in dept.upper():
#                     alert_placeholder.success("✅ Alert passed to Health Department")
#                 elif "FIRE" in dept.upper():
#                     alert_placeholder.success("✅ Alert passed to Fire Department")
#                 else:
#                     alert_placeholder.success("✅ Alert passed to Concerned Department")

#                 st.session_state.alert_sent = True

#             units_map = {
#                 "FIRE": [
#                     "🚒 Fire Engine 04 (ETA 3m)",
#                     "🧯 Rescue Team Alpha (ETA 5m)",
#                     "🚑 Ambulance ALS-1 (ETA 4m)"
#                 ],
#                 "HEALTH": [
#                     "🚑 Ambulance ALS-1 (ETA 4m)",
#                     "🏥 Trauma Van (ETA 6m)",
#                     "🚑 Mobile ICU (ETA 8m)"
#                 ],
#                 "POLICE": [
#                     "🚓 Highway Patrol 12 (ETA 8m)",
#                     "🚓 Police Unit 05 (ETA 10m)"
#                 ]
#             }

#             detected_type = "POLICE"
#             for key in units_map:
#                 if key in dept.upper():
#                     detected_type = key
#                     break

#             for unit in units_map[detected_type]:
#                 st.write(f"• {unit}")

#             colX, colY = st.columns(2)

#             with colX:
#                 if st.button("🛑 Recall Units", use_container_width=True):
#                     archive_incident("false_positive")
#                     clear_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.session_state.dispatch_cancelled = False
#                     st.rerun()

#             with colY:
#                 if st.button("🔄 Reset System", use_container_width=True):
#                     clear_state()
#                     st.session_state.auto_dispatch_active = False
#                     st.session_state.dispatch_cancelled = False
#                     st.rerun()

#         elif st.session_state.dispatch_cancelled:
#             st.error("🚫 No Units Dispatched — System in Cancelled State")

#     else:
#         st.success("System Standby — Monitoring All Active Feeds")

# # ===================================================== #
# # ================= RIGHT SIDE ========================= #
# # ===================================================== #
# with right_col:

#     st.markdown("### 🎥 Surveillance Evidence Panel")

#     # -------- ORIGINAL VIDEO -------- #
#     st.markdown("#### 📹 Original Video Feed")

#     if os.path.exists(r"C:\Users\akash\OneDrive\Desktop\Guardian\assets\videoplayback.1771582809422.publer.com.mp4"):
#         st.video(r"C:\Users\akash\OneDrive\Desktop\Guardian\assets\videoplayback.1771582809422.publer.com.mp4")
#     else:
#         st.info("Original video not available")

#     st.divider()

#     # -------- COLLISION FRAME -------- #
#     st.markdown("#### 🚗 Collision Detection Snapshot")

#     if os.path.exists("latest_collision.jpg"):
#         st.image("latest_collision.jpg", use_container_width=True)
#     else:
#         st.info("No collision frame available")

#     st.divider()

#     # # -------- QUICK STATUS PANEL -------- #
#     # st.markdown("#### 📊 Live Status")

#     # colA, colB, colC = st.columns(3)

#     # if incident:
#     #     colA.metric("Confidence", f"{confidence*100:.1f}%")
#     #     colB.metric("Severity", 
#     #                 severity_label if 'severity_label' in locals() and severity_label 
#     #                 else f"{severity*100:.1f}%")
#     # else:
#     #     colA.metric("Confidence", "—")
#     #     colB.metric("Severity", "—")

#     # colC.metric(
#     #     "Dispatch Mode",
#     #     "ACTIVE" if st.session_state.auto_dispatch_active else "STANDBY"
#     # )
#     # -------- QUICK STATUS PANEL -------- #
#     st.markdown("#### 📊 Live Status")

#     colA, colB, colC = st.columns(3)

#     if incident:
#         colA.metric("Confidence", f"{confidence*100:.1f}%")
#         colB.metric("Severity", 
#                     severity_label if 'severity_label' in locals() and severity_label 
#                     else f"{severity*100:.1f}%")
#     else:
#         colA.metric("Confidence", "—")
#         colB.metric("Severity", "—")

#     if st.session_state.dispatch_cancelled:
#         colC.metric("Dispatch Mode", "CANCELLED 🚫")
#     elif st.session_state.auto_dispatch_active:
#         colC.metric("Dispatch Mode", "ACTIVE 🚑")
#     else:
#         colC.metric("Dispatch Mode", "STANDBY ⏳")
# # -------------------- FOOTER -------------------- #
# st.divider()
# st.caption("Hackathon Demo | Autonomous AI Dispatch System | Human-in-the-Loop Control")

import streamlit as st
from datetime import datetime
import time
import json
import os
from typing import Optional

# -------------------- PAGE CONFIG -------------------- #
st.set_page_config(
    page_title="Autonomous Emergency Command Center",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------- 1. INITIALIZE SESSION STATE -------------------- #
# This block prevents the "KeyError: dispatch_cancelled" crash
if "dispatch_cancelled" not in st.session_state:
    st.session_state.dispatch_cancelled = False

if "auto_dispatch_active" not in st.session_state:
    st.session_state.auto_dispatch_active = False

if "alert_sent" not in st.session_state:
    st.session_state.alert_sent = False

if "incident_id" not in st.session_state:
    st.session_state.incident_id = None

# -------------------- ADVANCED STYLING -------------------- #
st.markdown("""
<style>
html, body, [class*="css"] {
    background-color: #0E1117;
    color: white;
}
.stProgress > div > div > div > div {
    background-color: #00ffaa;
}
.block-container {
    padding-top: 2rem;
}
.alert {
    padding: 15px;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
}
.critical {
    background-color: #8B0000;
    animation: blink 1s linear infinite;
}
@keyframes blink {
    50% { opacity: 0.5; }
}
</style>
""", unsafe_allow_html=True)

# -------------------- FILE HELPERS -------------------- #
def get_incident_data() -> Optional[dict]:
    if os.path.exists("dashboard_state.json"):
        with open("dashboard_state.json", "r") as f:
            return json.load(f)
    return None

def save_confirmation(status: str, confidence: float):
    with open("human_confirmed.json", "w") as f:
        json.dump({"status": status, "confidence": confidence}, f)

def archive_incident(tag: str = "false_positive"):
    os.makedirs("rejected_piece", exist_ok=True)
    if os.path.exists("latest_collision.jpg"):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.rename(
            "latest_collision.jpg",
            f"rejected_piece/{tag}_{timestamp}.jpg"
        )

def clear_state():
    for file in ["dashboard_state.json", "human_confirmed.json"]:
        if os.path.exists(file):
            try:
                os.remove(file)
            except Exception:
                pass

# -------------------- LOAD INCIDENT -------------------- #
incident = get_incident_data()

current_incident_id = None
if incident:
    current_incident_id = incident.get("last_incident_time")

# Reset flags if a NEW incident is detected
if current_incident_id != st.session_state.incident_id:
    st.session_state.auto_dispatch_active = False
    st.session_state.alert_sent = False
    st.session_state.dispatch_cancelled = False
    st.session_state.incident_id = current_incident_id

# -------------------- HEADER -------------------- #
col1, col2 = st.columns([4, 1])
with col1:
    st.markdown("## 🚨 AUTONOMOUS EMERGENCY COMMAND CENTER")
    st.caption("Real-Time AI Detection • Smart Dispatch • Human Override")
with col2:
    st.markdown(f"### {datetime.now().strftime('%H:%M:%S')}")
    st.caption("SYSTEM TIME")

st.divider()

# -------------------- MAIN LAYOUT -------------------- #
left_col, right_col = st.columns([1.2, 2.2], gap="large")

# ================= LEFT SIDE ========================== #
with left_col:
    st.markdown("### 🧠 AI Threat Assessment")

    if incident:
        dept = incident.get("department", "Unknown")
        confidence = float(incident.get("confidence", 0))
        raw_severity = incident.get("severity", confidence)

        # Severity Handling
        if isinstance(raw_severity, (int, float)):
            severity = float(raw_severity)
            severity_label = None
        elif isinstance(raw_severity, str):
            severity_label = raw_severity.upper()
            severity_map = {"LOW": 0.3, "MEDIUM": 0.6, "HIGH": 0.75, "CRITICAL": 0.9}
            severity = severity_map.get(severity_label, confidence)
        else:
            severity = confidence
            severity_label = None

        ai_report = incident.get("ai_report", "No analysis available")
        location = incident.get("location", "Unknown")
        timestamp = incident.get("timestamp", "—")
        AUTO_DISPATCH_THRESHOLD = 0.70

        # --------- EMERGENCY OVERRIDE PANEL --------- #
        st.markdown("#### 🛑 Emergency Override Panel")
        colKill, colResetKill = st.columns(2)
        with colKill:
            if st.button("🚫 CANCEL DISPATCH", width='stretch', key="kill_btn"):
                st.session_state.dispatch_cancelled = True
                st.session_state.auto_dispatch_active = False
                st.session_state.alert_sent = False
                st.rerun()
        # with colResetKill:
        #     if st.button("🔄 Restore System", width='stretch', key="restore_btn"):
        #         st.session_state.dispatch_cancelled = False
        #         st.rerun()

        st.divider()

        # --------- CRITICAL ALERT --------- #
        if severity >= 0.75:
            st.markdown('<div class="alert critical">🚨 CRITICAL INCIDENT DETECTED</div>', unsafe_allow_html=True)

        # --------- DECISION ENGINE --------- #
        st.markdown("#### 🔍 Decision Engine Transparency")
        colA, colB = st.columns(2)
        colA.metric("Confidence", f"{confidence*100:.1f}%")
        colB.metric("Severity", f"{severity*100:.1f}%")

        decision_ready = confidence >= AUTO_DISPATCH_THRESHOLD

        if st.session_state.dispatch_cancelled:
            st.error("🛑 Dispatch Blocked by Human Override")
        elif decision_ready:
            st.success("✔ Threshold Met — Eligible for Auto Dispatch")
        else:
            st.warning("⏳ Awaiting Threshold")

        # --------- AUTO DISPATCH TRIGGER --------- #
        if decision_ready and not st.session_state.auto_dispatch_active and not st.session_state.dispatch_cancelled:
            st.session_state.auto_dispatch_active = True
            save_confirmation("auto_confirmed", confidence)

        st.divider()
        st.markdown("#### 📌 Incident Details")
        st.write(f"**Dept:** {dept} | **Location:** {location}")
        st.info(ai_report)

        # --------- DISPATCH STATUS --------- #
        if st.session_state.auto_dispatch_active and not st.session_state.dispatch_cancelled:
            st.success("🚑 Units Dispatched")
            
            if not st.session_state.alert_sent:
                with st.spinner("Sending emergency alerts..."):
                    time.sleep(2) # Reduced for snappier demo
                    st.session_state.alert_sent = True
                    st.toast(f"Alert sent to {dept} Department!", icon="✅")

            units_map = {
                "FIRE": ["🚒 Fire Engine 04 (3m)", "🧯 Rescue Alpha (5m)"],
                "HEALTH": ["🚑 Ambulance ALS-1 (4m)", "🏥 Trauma Van (6m)"],
                "POLICE": ["🚓 Highway Patrol 12 (8m)", "🚓 Police Unit 05 (10m)"]
            }
            
            detected_type = next((k for k in units_map if k in dept.upper()), "POLICE")
            for unit in units_map[detected_type]:
                st.write(f"• {unit}")

            colX, colY = st.columns(2)
            with colX:
                if st.button("🛑 Recall Units", width='stretch', key="recall_final"):
                    archive_incident("false_positive")
                    clear_state()
                    st.session_state.auto_dispatch_active = False
                    st.rerun()
            with colY:
                if st.button("🔄 Reset System", width='stretch', key="reset_final"):
                    clear_state()
                    st.session_state.auto_dispatch_active = False
                    st.rerun()
    else:
        st.success("System Standby — Monitoring Feeds")

# ================= RIGHT SIDE ========================= #
with right_col:
    st.markdown("### 🎥 Surveillance Evidence Panel")
    
    st.markdown("#### 📹 Original Video Feed")
    # Using 'r' string for Windows paths
    vid_path = r"C:\Users\akash\OneDrive\Desktop\Guardian\assets\videoplayback.1771582809422.publer.com.mp4"
    if os.path.exists(vid_path):
        st.video(vid_path, width='stretch') # Fixed parameter
    else:
        st.info("Original video not available")

    st.divider()
    st.markdown("#### 🚗 Collision Snapshot")
    if os.path.exists("latest_collision.jpg"):
        st.image("latest_collision.jpg", width='stretch') # Fixed parameter
    else:
        st.info("No collision frame available")

    st.divider()
    st.markdown("#### 📊 Live Status")
    colA, colB, colC = st.columns(3)
    if incident:
        colA.metric("Confidence", f"{confidence*100:.1f}%")
        colB.metric("Severity", severity_label if (severity_label) else f"{severity*100:.1f}%")
    else:
        colA.metric("Confidence", "—")
        colB.metric("Severity", "—")

    status_text = "CANCELLED 🚫" if st.session_state.dispatch_cancelled else ("ACTIVE 🚑" if st.session_state.auto_dispatch_active else "STANDBY ⏳")
    colC.metric("Dispatch Mode", status_text)

st.divider()
st.caption("Hackathon Demo | 2026 Autonomous AI Dispatch System")