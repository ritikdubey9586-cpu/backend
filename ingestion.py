import os
# 🟢 RULE 1: OpenCV import hone se PEHLE environment variable set karna zaroori hai
# Yeh poore Python process ke liye RTSP over TCP force kar deta hai.
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp"

import cv2
import threading
import time

class HighPerformanceStreamConsumer:
    def __init__(self, camera_id, rtsp_url):
        self.camera_id = camera_id
        self.rtsp_url = rtsp_url
        self.frame = None
        self.pts_timestamp = 0.0
        self.is_running = False
        self.thread = None

    def start_stream_pipeline(self):
        """Bina thread loop stall kiye background network pipelines deploy karna"""
        self.is_running = True
        self.thread = threading.Thread(target=self._capture_worker, daemon=True)
        self.thread.start()
        print(f"[+] Multi-Stream Pipeline Activated for Core Node: {self.camera_id}")

    def _capture_worker(self):
        # 🟢 RULE 1 (Alternative for backend): FFMPEG low latency flags
        # Ab isko openCV handle karega
        cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)
        
        # 🟢 RULE 5: Exponential Backoff ke liye initial delay 2 second set kiya
        reconnect_delay = 2 
        
        while self.is_running:
            ret, frame = cap.read()
            
            # Rule Verification: Scene discontinuity/camera disconnect loop handle karna
            if not ret:
                print(f"[!] Warning: Camera {self.camera_id} connection dropped. Reconnecting in {reconnect_delay}s...")
                cap.release()
                
                # 🟢 RULE 5: Exponential Backoff implementation (Max limit 30 seconds)
                time.sleep(reconnect_delay)
                reconnect_delay = min(reconnect_delay * 2, 30)
                
                cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)
                continue
            
            # Connection successful hone par delay ko wapas reset kar do
            reconnect_delay = 2
            
            self.frame = frame
            
            # 🟢 RULE 3: Drive timestamps directly from video Presentation Time Stamp (PTS)
            # time.time() ko hata kar OpenCV ka built-in PTS extractor use kiya hai
            self.pts_timestamp = cap.get(cv2.CAP_PROP_POS_MSEC)

    def get_latest_frame_matrix(self):
        """Returns the synchronized matrix array and raw hardware PTS ticks"""
        return self.frame, self.pts_timestamp

    def stop_pipeline(self):
        self.is_running = False
        if self.thread:
            self.thread.join()
        print(f"[-] Node Pipeline {self.camera_id} suspended.")
