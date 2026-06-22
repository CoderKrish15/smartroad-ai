# AI Pothole Prediction System
### YOLOv8 + GPS Tracking + Danger Zone Alerts

Works with **images** and **video**. Detects potholes, tags them with GPS,
flags dangerous road sections (>15 potholes/km), and alerts government authorities
via Email, SMS, and REST API.

---

## Project Structure

```
pothole_project/
├── main.py               ← Run this (entry point)
├── train.py              ← Run once to train model
├── processor.py          ← Image + video detection engine
├── gps_tracker.py        ← GPS coordinates module
├── detection_logger.py   ← Saves detections to CSV
├── prediction_engine.py  ← 1 km danger zone analysis
├── alert_dispatcher.py   ← Email / SMS / API alerts
├── requirements.txt
│
├── images/               ← Put test images here (.jpg / .png)
├── videos/               ← Put test videos here (.mp4 / .avi)
├── output/               ← Annotated results saved here
│   └── frames/           ← Video frame snapshots saved here
├── logs/
│   └── detections.csv    ← All detections logged here
└── alerts/               ← Alert JSON files saved here
```

---

## Setup (Step by Step)

### Step 1 — Open project in VS Code
```
File → Open Folder → select pothole_project/
```

### Step 2 — Create virtual environment
```bash
python -m venv venv

# Activate (Windows):
venv\Scripts\activate

# Activate (Mac/Linux):
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Train the model (run once)
```bash
python train.py
```
This downloads your Roboflow dataset and trains YOLOv8.
Best model saved to: `runs/pothole_train/weights/best.pt`

---

## Running the System

### Interactive menu (easiest)
```bash
python main.py
```
Select from the menu:
- 1 → process images
- 2 → process video
- 3 → both
- 4 → view danger zone report
- 5 → clear logs

### Command line (direct)
```bash
# Images only
python main.py --mode images

# Video only
python main.py --mode video

# Both
python main.py --mode both

# Just show danger zone report from saved logs
python main.py --mode report

# Clear old logs before running
python main.py --mode video --clear-log
```

---

## GPS Configuration

Edit `gps_tracker.py` — change `GPS_MODE`:

| Mode | When to use |
|------|-------------|
| `"mock"` | Testing — simulates GPS movement along a route |
| `"manual"` | Fixed location — set `MANUAL_LAT` and `MANUAL_LON` |
| `"real"` | Hardware GPS connected via `gpsd` |

---

## Alert Configuration

Edit `alert_dispatcher.py`:

```python
ENABLE_EMAIL = False   # Set True and fill EMAIL_FROM, EMAIL_PASS, EMAIL_TO
ENABLE_SMS   = False   # Set True and fill Twilio credentials
ENABLE_API   = False   # Set True and fill GOVT_API_URL
ENABLE_FILE  = True    # Always on — saves JSON to /alerts
```

Alert files are always saved to `alerts/` even without email/SMS.

---

## Danger Zone Logic

- Every pothole detection is logged with GPS coordinates
- A sliding 1 km window scans all detections
- If **>15 potholes** found within any 1 km stretch → DANGER ZONE
- Severity levels:
  - **MEDIUM** : 15–19 potholes/km
  - **HIGH**   : 20–29 potholes/km
  - **CRITICAL**: 30+ potholes/km

---

## Output Files

| File | Description |
|------|-------------|
| `output/pred_*.jpg` | Annotated images with detection boxes |
| `output/pred_*.mp4` | Annotated video with live overlay |
| `output/frames/*.jpg` | Video frame snapshots |
| `logs/detections.csv` | All detections with GPS + confidence |
| `alerts/alert_*.json` | Danger zone alert records |
