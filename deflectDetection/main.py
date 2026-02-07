from ultralytics import YOLO

model = YOLO("yolov8n.pt")

dataset = r"C:\Users\teamz\Downloads\archive\pcb-defect-dataset\data.yaml"
model.train(data=dataset, epochs=5, imgsz=128, batch=16, device=0)

