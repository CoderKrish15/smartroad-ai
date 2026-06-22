import os
import cv2
from flask import Flask, render_template, request
from detector import detect_video, detect_potholes

app = Flask(__name__)
UPLOAD_FOLDER, OUTPUT_FOLDER = "uploads", "static/outputs"

# Ensure directories exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file")
        if file:
            filename = file.filename
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            ext = filename.lower()

            # --- Video Processing Section ---
            if ext.endswith((".mp4", ".avi")):
                out_name = f"proc_{filename}.mp4"
                # Path for the peak-detection frame to be used in the report
                report_img_name = f"report_frame_{filename}.jpg"
                report_img_path = os.path.join(OUTPUT_FOLDER, report_img_name)
                
                # detect_video returns the unique pothole count across the duration
                count = detect_video(filepath, os.path.join(OUTPUT_FOLDER, out_name), report_img_path)
                
                return render_template("video.html", 
                                     video_path=f"outputs/{out_name}", 
                                     report_img=f"outputs/{report_img_name}",
                                     count=count)

            # --- Image Processing Section (Added .webp support) ---
            elif ext.endswith((".jpg", ".png", ".jpeg", ".webp")):
                img = cv2.imread(filepath)
                
                # Check if image was loaded correctly
                if img is None:
                    return "Error: Unsupported image format or corrupted file.", 400
                
                # detect_potholes returns annotated image, detections list, and danger boolean
                ann, det, danger = detect_potholes(img)
                
                # Determine output filename (saving processed image)
                out_name = f"pred_{filename}"
                cv2.imwrite(os.path.join(OUTPUT_FOLDER, out_name), ann)
                
                return render_template("image.html", 
                                     image_path=f"outputs/{out_name}", 
                                     count=len(det), 
                                     danger=danger)
    
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)