import cv2
from ultralytics import YOLO
import requests
import time
import os
import ssl
from datetime import datetime
import math
import json


# ==============================
# 🔥 ADDED: Semantic Routing Imports
# ==============================
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# ==============================
# SYSTEM SETUP
# ==============================

ssl._create_default_https_context = ssl._create_unverified_context
os.makedirs("memory", exist_ok=True)

# ==============================
# 🔥 ADDED: Semantic Model Setup
# ==============================

print("🔎 Loading Semantic Department Model...")
semantic_model = SentenceTransformer('all-MiniLM-L6-v2')

department_profiles = {
    "🔥 KERALA FIRE AND RESCUE SERVICES":[
    "A vehicle crash involving fire and smoke requiring fire suppression.",
    "A road accident where flames are visible from the engine compartment.",
    "Emergency responders extinguishing a burning vehicle after collision.",
    "A traffic accident with fuel leakage creating fire hazard risk.",
    "Smoke rising from a damaged car after impact.",
    "Firefighters performing rescue operation at a crash site.",
    "A vehicle rollover followed by engine fire outbreak.",
    "Road accident involving explosion risk due to fuel spill.",
    "Crash scene requiring hydraulic rescue tools for extrication.",
    "Multi-vehicle collision with potential fire ignition.",
    "Fire brigade deployed for roadside vehicle blaze.",
    "Emergency response to burning car after high-speed impact.",
    "Hazardous smoke emission following road accident.",
    "Structural vehicle damage with risk of fire escalation.",
    "Rescue team stabilizing vehicle before extraction.",
    "Car engulfed in flames after collision.",
    "Emergency containment of roadside fire incident.",
    "Fire suppression foam deployed at crash location.",
    "Overturned truck emitting smoke and flames.",
    "Combustion hazard detected at accident site.",
    "Fire control measures activated after crash.",
    "Thermal hazard present in damaged vehicle.",
    "Emergency ladder and hose deployment at crash.",
    "Firefighters evacuating civilians from burning car.",
    "Vehicle engine overheating leading to fire risk.",
    "Post-collision blaze requiring urgent fire response.",
    "Fuel tank rupture increasing explosion danger.",
    "Fire rescue unit responding to highway accident.",
    "Hazardous material risk at crash scene.",
    "Emergency suppression of roadside combustion.",
    "Smoke-filled accident zone requiring rescue support.",
    "Fire alarm triggered due to vehicle blaze.",
    "Crash involving ignition of flammable materials.",
    "Rescue team handling thermal emergency.",
    "Fire and rescue intervention required immediately.",
    "Burning debris scattered across roadway.",
    "Emergency extinguishing of post-collision flames.",
    "Fire hazard due to electrical short circuit after crash.",
    "Rescue personnel operating in high-temperature zone.",
    "Immediate suppression required to prevent fire spread.",
    "Road collision with visible combustion.",
    "Gas leakage detected at accident location.",
    "Fire containment perimeter established.",
    "Rescue crew managing blaze control.",
    "Crash scene classified as fire emergency.",
    "Active flames observed after vehicle impact.",
    "Thermal imaging used to detect hidden fire.",
    "Engine compartment fully ignited post collision.",
    "Emergency fire response team deployed.",
    "Fire and rescue department intervention necessary." ],


    "🏥 HEALTH DEPARTMENT":
    [
    "A road accident involving injured passengers requiring medical assistance.",
    "Victims trapped inside vehicle with visible injuries.",
    "Emergency medical team providing first aid at crash site.",
    "Critical trauma observed after vehicle collision.",
    "Casualties requiring ambulance transport.",
    "Injured driver receiving CPR after accident.",
    "Road crash with severe bodily injuries.",
    "Paramedics stabilizing victim before evacuation.",
    "Passenger unconscious after high-speed collision.",
    "Multiple casualties reported at accident scene.",
    "Emergency medical response required immediately.",
    "Spinal precaution taken during victim extraction.",
    "Trauma management at roadside accident.",
    "Blood loss observed in crash victim.",
    "Injured pedestrians at collision location.",
    "Ambulance dispatched for medical emergency.",
    "Victim suffering fractures due to impact.",
    "Severe head injury reported at crash.",
    "Triage assessment initiated at accident site.",
    "Medical evacuation required for injured persons.",
    "Life-saving intervention in progress.",
    "Emergency resuscitation after road accident.",
    "Casualty stabilization before hospital transfer.",
    "Critical patient requiring oxygen support.",
    "Victim trapped and bleeding inside vehicle.",
    "Immediate trauma care needed.",
    "Injury severity classified as high.",
    "Emergency health services activated.",
    "Medical responders assisting crash victims.",
    "Road collision causing bodily harm.",
    "First responders assessing injury level.",
    "Passenger suffering internal injuries.",
    "Medical crisis following traffic accident.",
    "Unconscious victim extracted from car.",
    "Ambulance sirens heard at crash site.",
    "Emergency health protocol initiated.",
    "Severe trauma case requiring intensive care.",
    "Accident resulting in multiple injured individuals.",
    "Medical stabilization performed roadside.",
    "Victim in critical condition after impact.",
    "Fractures and bleeding observed.",
    "CPR administered during rescue.",
    "Emergency medical triage ongoing.",
    "Patient transferred on stretcher.",
    "Crash classified as medical emergency.",
    "Life-threatening injuries detected.",
    "Rapid paramedic intervention required.",
    "Trauma center notified.",
    "Victim responsive but severely injured.",
    "Health department response necessary."
    ]
}

profile_embeddings = {
    dept: semantic_model.encode(desc)
    for dept, desc in department_profiles.items()
}

# def semantic_classify(report_text, threshold=0.40):
#     report_embedding = semantic_model.encode(report_text)

#     scores = {}
#     for dept, emb in profile_embeddings.items():
#         similarity = cosine_similarity([report_embedding], [emb])[0][0]
#         scores[dept] = similarity

#     best_dept = max(scores, key=scores.get)

#     if scores[best_dept] >= threshold:
#         return best_dept, round(scores[best_dept], 3)
#     else:
#         return "✅ NO ESCALATION REQUIRED", round(scores[best_dept], 3)

def semantic_classify(report_text, threshold=0.40):

    report_embedding = semantic_model.encode(report_text)

    scores = {}

    for dept, embeddings in profile_embeddings.items():

        # Compute similarity against all anchors
        similarities = cosine_similarity(
            [report_embedding],
            embeddings
        )[0]

        best_similarity = max(similarities)
        scores[dept] = best_similarity

    best_dept = max(scores, key=scores.get)

    if scores[best_dept] >= threshold:
        return best_dept, round(scores[best_dept], 3)
    else:
        return "✅ NO ESCALATION REQUIRED", round(scores[best_dept], 3)

#==============================
# IoU Calculation
# ==============================

def calculate_iou(box1, box2):
    x1, y1 = max(box1[0], box2[0]), max(box1[1], box2[1])
    x2, y2 = min(box1[2], box2[2]), min(box1[3], box2[3])
    intersection = max(0, x2 - x1) * max(0, y2 - y1)
    area1 = (box1[2] - box1[0]) * (box1[3] - box1[1])
    area2 = (box2[2] - box2[0]) * (box2[3] - box2[1])
    union = area1 + area2 - intersection
    return intersection / union if union > 0 else 0

# ==============================
# Centroid Calculation
# ==============================

def get_centroid(box):
    x1, y1, x2, y2 = box
    return (x1 + x2) / 2, (y1 + y2) / 2

# ==============================
# YOLO MODEL (WITH TRACKING)
# ==============================

model = YOLO("yolo11n.pt").to('cuda')

VIDEO_PATH = r"C:\Users\akash\OneDrive\Desktop\Guardian\assets\videoplayback.1771582809422.publer.com.mp4"
cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print(f"❌ Error: Could not open video file.")
    exit()

print("🛡️ Guardian Vision Active - Demo Mode (Velocity Enabled)")

last_alert_time = 0
vehicle_history = {}

# ==============================
# MAIN LOOP
# ==============================

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    current_time = time.time()
    results = model.track(frame, persist=True, conf=0.5, verbose=False)

    car_boxes = []

    for result in results:
        if result.boxes.id is None:
            continue

        for box in result.boxes:
            label = model.names[int(box.cls[0])]
            if label not in ["car", "truck", "motorcycle"]:
                continue

            coords = box.xyxy[0].tolist()
            object_id = int(box.id[0])
            car_boxes.append(coords)

            cv2.rectangle(frame,
                          (int(coords[0]), int(coords[1])),
                          (int(coords[2]), int(coords[3])),
                          (0, 255, 0), 2)

            centroid = get_centroid(coords)

            if object_id in vehicle_history:
                prev_data = vehicle_history[object_id]
                prev_pos = prev_data["position"]
                prev_time = prev_data["time"]

                time_diff = current_time - prev_time

                if time_diff > 0:
                    distance = math.sqrt(
                        (centroid[0] - prev_pos[0])**2 +
                        (centroid[1] - prev_pos[1])**2
                    )

                    velocity = distance / time_diff
                    prev_velocity = prev_data.get("velocity", 0)

                    if prev_velocity > 60 and velocity < 10:
                        print(f"⚠ Sudden Stop Detected (ID {object_id})")

                    vehicle_history[object_id]["velocity"] = velocity

                    cv2.putText(frame,
                                f"V:{int(velocity)}",
                                (int(coords[0]), int(coords[1]) - 10),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.5,
                                (255, 0, 0),
                                2)

            vehicle_history[object_id] = {
                "position": centroid,
                "time": current_time,
                "velocity": vehicle_history.get(object_id, {}).get("velocity", 0)
            }

    # ==============================
    # COLLISION CHECK
    # ==============================

    for i in range(len(car_boxes)):
        for j in range(i + 1, len(car_boxes)):
            iou_score = calculate_iou(car_boxes[i], car_boxes[j])

            if iou_score > 0.15 and (current_time - last_alert_time) > 15:

                print(f"🚨 ALERT: Possible Collision! IoU: {iou_score:.2f}")

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                img_name = f"memory/crash_{timestamp}.jpg"
                cv2.imwrite(img_name, frame)
                cv2.imwrite("latest_collision.jpg", frame)

                try:
                    with open(img_name, "rb") as f:
                        response = requests.post(
                            "http://localhost:8000/analyze-crash",
                            files={"file": f},
                            timeout=15
                        )

                    if response.status_code == 200:
                            result = response.json()
                            data_text = result['analysis']

                            # 1️⃣ NEGATIVE FILTER
                            safe_keywords = ["passing each other", "driving normally", "no collision", "waiting"]
                            is_safe = any(k in data_text.lower() for k in safe_keywords)

                            # 2️⃣ POSITIVE FILTER
                            incident_keywords = ["crash", "collision", "accident", "impact", "hit"]
                            is_real_incident = any(k in data_text.lower() for k in incident_keywords)

                            # ---------------- REAL INCIDENT ----------------
                            if is_real_incident and not is_safe:

                                print(f"🤖 AI Report: {data_text}")

                                dept, confidence = semantic_classify(data_text)

                                print(f"🚨 DEPARTMENT: {dept}")
                                print(f"📊 Semantic Confidence: {confidence}")

                                # 🔴 Save fixed latest collision image for dashboard
                                cv2.imwrite("latest_collision.jpg", frame)

                                state_payload = {
                                    "last_incident_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                                    "severity": "CRITICAL",
                                    "location": "NH 66, Sector 12 - Highway Camera 04",
                                    "ai_report": data_text,
                                    "department": dept,
                                    "confidence": float(confidence),
                                    "active": True,
                                    "image_path": "latest_collision.jpg"
                                }

                                with open("dashboard_state.json", "w") as f:
                                    json.dump(state_payload, f)

                            # ---------------- FALSE POSITIVE ----------------
                            else:
                                print(f"⚪ AI Filtered (Non-Incident): {data_text[:50]}...")
                                print("🚨 DEPARTMENT: ✅ NO ESCALATION REQUIRED")

                                # 🧹 Remove old collision image if exists
                                if os.path.exists("latest_collision.jpg"):
                                    os.remove("latest_collision.jpg")

                            last_alert_time = current_time

                    else:
                        print(f"⚠️ Server Busy: {response.status_code}")


                except Exception as e:
                    print(f"⏳ Processing Error: {e}")

        cv2.putText(frame,
                    "COOLDOWN: ANALYSIS IN PROGRESS"
    if (current_time - last_alert_time) < 15:,
                    (30, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2)

    # cv2.imshow("Guardian - Edge Vision (Velocity Enabled)", frame)
    cv2.imwrite("live_frame.jpg", frame)

    cv2.imshow("Guardian - Edge Vision (Velocity Enabled)", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()

