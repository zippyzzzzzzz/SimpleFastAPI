from ultralytics import YOLO
import uuid
import os
import cv2
import glob

def clear_media():
    files = glob.glob("media/*.jpg")
    for f in files:
        try:
            os.remove(f)
        except:
            pass

model = YOLO("models/best.pt")

os.makedirs("media", exist_ok=True)

# ---------------- IOU function ----------------
def iou(box1, box2):
    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])
    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])

    inter = max(0, x2 - x1) * max(0, y2 - y1)

    area1 = (box1[2]-box1[0]) * (box1[3]-box1[1])
    area2 = (box2[2]-box2[0]) * (box2[3]-box2[1])

    return inter / (area1 + area2 - inter + 1e-6)

# ---------------- Detect function ----------------
def detect(image_path):

    results = model.predict(source=image_path, imgsz=640, conf=0.5)
    r = results[0]

    img = cv2.imread(image_path)

    raw_boxes = []

    # collect boxes
    for b in r.boxes:
        cls = int(b.cls[0])
        conf = float(b.conf[0])
        x1, y1, x2, y2 = map(int, b.xyxy[0])

        raw_boxes.append({
            "label": model.names[cls],
            "confidence": conf,
            "x1": x1,
            "y1": y1,
            "x2": x2,
            "y2": y2
        })

    # -------- Remove overlapping boxes --------
    filtered = []

    for box in sorted(raw_boxes, key=lambda x: x["confidence"], reverse=True):
        keep = True
        for f in filtered:
            if iou(
                (box["x1"], box["y1"], box["x2"], box["y2"]),
                (f["x1"], f["y1"], f["x2"], f["y2"])
            ) > 0.5:
                keep = False
                break

        if keep:
            filtered.append(box)

    # -------- Draw boxes --------
    for d in filtered:
        cv2.rectangle(
            img,
            (d["x1"], d["y1"]),
            (d["x2"], d["y2"]),
            (0,255,0),
            2
        )

        cv2.putText(
            img,
            f'{d["label"]} {d["confidence"]:.2f}',
            (d["x1"], d["y1"]-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0,255,0),
            2
        )

    # -------- Save image --------
    clear_media()

    filename = f"{uuid.uuid4().hex}.jpg"
    save_path = os.path.join("media", filename)
    cv2.imwrite(save_path, img)

    image_url = f"/media/{filename}"

    return {
        "results": filtered,
        "defect_count": len(filtered),
        "image_url": image_url
    }
