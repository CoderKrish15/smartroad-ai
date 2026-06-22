from ultralytics import YOLO
import cv2
import os
from tracker import Tracker

MODEL_PATH = os.path.join("model", "best.pt")
model = YOLO(MODEL_PATH) if os.path.exists(MODEL_PATH) else YOLO("yolov8n.pt")
#tracker = Tracker()

def detect_potholes(frame):
    if frame is None: return None, [], False
    h_img, w_img = frame.shape[:2]
    img_area = h_img * w_img
    
    results = model.predict(frame, conf=0.5, iou=0.4, verbose=False)
    detections, has_large = [], False
    annotated = frame.copy()
    
    if results[0].boxes:
        for i, box in enumerate(results[0].boxes):
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            detections.append([x1, y1, x2, y2])
            
            area = (x2 - x1) * (y2 - y1)
            # Logic: If a single pothole is larger than 5% of the image area
            if (area / img_area) > 0.05:
                has_large = True
            
            p_id = i + 1
            cv2.rectangle(annotated, (x1, y1), (x2, y2), (255, 0, 0), 3)
            cv2.putText(annotated, f"ID: {p_id}", (x1, y1 - 15), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 0, 0), 2)

    # UPDATED LOGIC: Trigger 'has_large' (Danger Zone) if count > 4 
    if len(detections) > 4:
        has_large = True

    return annotated, detections, has_large

def detect_video(video_path, output_path, best_frame_path):
    tracker = Tracker()
    cap = cv2.VideoCapture(video_path)
    width, height = int(cap.get(3)), int(cap.get(4))
    fps = int(cap.get(cv2.CAP_PROP_FPS)) or 20
    out = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*'avc1'), fps, (width, height))
    
    unique_ids = set()
    max_detections_count = -1
    best_frame = None

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret: break
        
        # Get detections for the current frame
        annotated_temp, detections, _ = detect_potholes(frame)
        
        # Update tracker for unique counting
        current_tracked = tracker.update(detections)
        
        # Save the frame with the most potholes for the report
        if len(detections) > max_detections_count:
            max_detections_count = len(detections)
            best_frame = annotated_temp.copy()

        # Draw the tracking IDs on the output video
        for x1, y1, x2, y2, obj_id in current_tracked:
            unique_ids.add(obj_id)
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.putText(frame, f"ID:{obj_id}", (x1, y1-15), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
        
        out.write(frame)
    
    # Save the "Best Frame" as a static image for the report
    if best_frame is not None:
        cv2.imwrite(best_frame_path, best_frame)
    
    cap.release()
    out.release()
    return len(unique_ids)
