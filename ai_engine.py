import cv2
import re
from ultralytics import YOLO
import easyocr

class KawachAIEngine:
    def __init__(self):
        print("[*] Initializing KAWACH-SENTINEL Production AI Core...")
        # 🟢 Real YOLOv8 Weights Loading Engine (Nano Architecture for High-FPS Execution)
        self.vehicle_model = YOLO("yolov8n.pt") 
        
        # 🟢 PRODUCTION CHECK: GPU available hai toh use karo, nahi toh CPU (Live stream ke liye True hona sahi hai)
        # Agar aapke server par GPU hai, toh isko True rakhein taaki frame delay na ho
        self.ocr_reader = easyocr.Reader(['en'], gpu=True) 
        print("[+] Production Neural Weights and Language Models Sync Complete.")

    def process_video_frame(self, frame_matrix):
        """Live frame ke pixel matrix se real vehicle bounding-boxes aur character recognition nikalna"""
        if frame_matrix is None or isinstance(frame_matrix, str):
            return None, []

        # 🟢 RULE COMPLIANCE: Uniform grid handle karne ke liye frame ka resolution check karna
        h_img, w_img, _ = frame_matrix.shape
        
        # YOLO Inference with explicit sizing for performance stability across mixed resolutions
        # imgsz=640 karne se saare alag-alag cameras ka load uniform (ek jaisa) ho jata hai
        results = self.vehicle_model(frame_matrix, classes=[2, 3, 5, 7], imgsz=640, verbose=False)
        detected_entities = []
        
        for result in results:
            boxes = result.boxes
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                confidence = float(box.conf[0])
                
                # Bounding box coordinates boundary correction
                x1, y1 = max(0, x1), max(0, y1)
                x2, y2 = min(w_img, x2), min(h_img, y2)
                
                # Dynamic Image Slicing: Extracting the bounding box region matrix
                cropped_vehicle = frame_matrix[y1:y2, x1:x2]
                
                if cropped_vehicle.size > 0:
                    h, w, _ = cropped_vehicle.shape
                    # Thoda resolution threshold badhaya taaki bohot choti/dhundli gaadiyon par OCR fast chale
                    if h > 50 and w > 50:
                        # Scanning lower section where plates exist
                        plate_area_crop = cropped_vehicle[int(h*0.50):h, 0:w]
                        
                        # Real Optical Character Recognition string extraction
                        ocr_result = self.ocr_reader.readtext(plate_area_crop)
                        
                        detected_plate_text = ""
                        for (bbox, text, prob) in ocr_result:
                            # Strict cleaning regex filters eliminating noise symbols and spaces
                            clean_text = re.sub(r'[^A-Za-z0-9]', '', text).upper()
                            if len(clean_text) >= 4:
                                detected_plate_text = clean_text
                                break
                        
                        if detected_plate_text:
                            detected_entities.append({
                                "type": "Vehicle Tracked via Neural Networks",
                                "box": [x1, y1, x2, y2],
                                "confidence": round(confidence, 2),
                                "license_plate": detected_plate_text
                            })
                        
        return frame_matrix, detected_entities
