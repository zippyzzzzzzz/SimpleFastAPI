from ultralytics import YOLO

# โหลดโมเดล
model = YOLO("best.pt")

print(model.names)


# predict
results = model.predict(
    source="temp.jpg",
    conf=0.25,
    imgsz=640,
    save=True
)

found = False

for r in results:
    if r.boxes is not None:
        for b in r.boxes:
            found = True
            cls = int(b.cls[0])
            conf = float(b.conf[0])
            print(model.names[cls], round(conf, 3))

if not found:
    print("No defect detected")
