import threading
import queue
import time
from ingestion import HighPerformanceStreamConsumer
from ai_engine import KawachAIEngine
from database import log_intercept_to_db, is_plate_blacklisted

class LivePipelineBroker:
    def __init__(self, camera_id, rtsp_url):
        print(f"[*] Initializing Core Pipeline Broker for Node: {camera_id}")
        self.camera_id = camera_id
        self.rtsp_url = rtsp_url
        
        # Multi-threaded queue setup to buffer frames and prevent network choking
        self.frame_queue = queue.Queue(maxsize=30)
        
        # Initializing ingestion consumer and AI core layers
        self.consumer = HighPerformanceStreamConsumer(camera_id, rtsp_url)
        self.ai_engine = KawachAIEngine()
        
        self.is_processing = False
        self.broker_thread = None

    def start_pipeline_broker(self):
        """Activates stream capture workers and starts the internal AI dispatch thread"""
        self.is_processing = True
        
        # Start ingestion network thread directly from ingestion class
        self.consumer.start_stream_pipeline()
        
        # Start local background processing worker thread
        self.broker_thread = threading.Thread(target=self._processing_worker, daemon=True)
        self.broker_thread.start()
        print(f"[+] Pipeline Broker active and processing frames for {self.camera_id}")

    def _processing_worker(self):
        """Internal worker looping over frame buffers to trigger matrix inference"""
        while self.is_processing:
            # Extract latest synchronized matrix frame array and raw PTS values
            frame, pts_timestamp = self.consumer.get_latest_frame_matrix()
            
            if frame is None:
                time.sleep(0.01) # Minimal sleep to keep CPU cool during buffering ticks
                continue
                
            # Trigger real-time computer vision inference over the bounding-box regions
            processed_frame, detected_entities = self.ai_engine.process_video_frame(frame)
            
            for entity in detected_entities:
                plate = entity.get("license_plate")
                confidence = entity.get("confidence")
                
                # Live watchlist crosscheck execution using database layers
                if plate and is_plate_blacklisted(plate):
                    timestamp = time.strftime('%X')
                    print(f"[🚨 INTERCEPT] Match Detected: {plate} at Node {self.camera_id} | PTS: {pts_timestamp}ms")
                    
                    # Store validated alert data straight into SQLite tables for persistence
                    log_intercept_to_db(
                        camera_id=self.camera_id,
                        license_plate=plate,
                        state="LIVE_MOCK_STATE", # In production, pull state properties map from api/ingest
                        city="LIVE_MOCK_CITY",
                        junction="LIVE_MOCK_JUNCTION",
                        pts_clock=pts_timestamp,
                        timestamp=timestamp
                    )
            
            # Control frame consumption pace to align with 30fps stream rhythms
            time.sleep(1 / 30)

    def shutdown_pipeline_broker(self):
        """Gracefully halts stream connections and stops internal AI loops"""
        print(f"[-] Terminating Pipeline Broker for Node: {self.camera_id}")
        self.is_processing = False
        self.consumer.stop_pipeline()
        if self.broker_thread:
            self.broker_thread.join()
        print(f"[+] Broker loop safely disconnected for {self.camera_id}.")
