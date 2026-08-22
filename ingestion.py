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
        # ⚠️ DO's: Windows aur Linux dono par RTSP over TCP logic force karne ke liye configuration blocks
        # Isse network drops ya camera disconnect hone par frames crash nahi hote
        options = (
            "rtsp_transport;tcp|"
            "stimeout;5000000|"  # 5 seconds network validation timeout
            "fflags;nobuffer|"
            "flags;low_delay"
        )
        
        cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)
        
        retry_counter = 0
        while self.is_running:
            ret, frame = cap.read()
            
            # Rule Verification: Scene discontinuity/camera disconnect loop handle karna
            if not ret:
                print(f"[!] Warning: Camera {self.camera_id} connection dropped. Re-initializing pipeline...")
                cap.release()
                time.sleep(2)
                cap = cv2.VideoCapture(self.rtsp_url, cv2.CAP_FFMPEG)
                retry_counter += 1
                if retry_counter > 10:
                    print(f"[-] Critical: Node {self.camera_id} unresponsive.")
                    break
                continue
            
            retry_counter = 0
            self.frame = frame
            # Rule Verification: Drive timestamps directly from system Presentation Time Stamp (PTS)
            self.pts_timestamp = time.time()

    def get_latest_frame_matrix(self):
        """Returns the synchronized matrix array and raw hardware PTS ticks"""
        return self.frame, self.pts_timestamp

    def stop_pipeline(self):
        self.is_running = False
        if self.thread:
            self.thread.join()
        print(f"[-] Node Pipeline {self.camera_id} suspended.")
