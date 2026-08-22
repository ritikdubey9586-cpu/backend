from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import asyncio
import time
import json
import random

app = FastAPI(title="KAWACH-SENTINEL: Pan-India Command Center")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

connected_dashboard_sockets = []

BLACK_LISTED_WATCHLIST = ["GJ01AB1234", "DL3CZZ9999", "MH12XX5555", "KA51BB7777", "HR26CC9999", "GJ01XY7890"]

INDIA_STATES_NODES = [
    {"state": "GUJARAT", "city": "Surat", "junction": "Char Rasta Crossroads"},
    {"state": "DELHI", "city": "New Delhi", "junction": "Connaught Place Ring Road"},
    {"state": "MAHARASHTRA", "city": "Mumbai", "junction": "Marine Drive Junction"},
    {"state": "KARNATAKA", "city": "Bengaluru", "junction": "Silk Board Flyover Cam"},
    {"state": "RAJASTHAN", "city": "Jaipur", "junction": "Ajmer Road Interception Node"}
]

@app.on_event("startup")
async def initialize_sandbox_environment():
    print("\n" + "="*60)
    print(" 🚨 KAWACH-SENTINEL PAN-INDIA CENTRAL GATEWAY ACTIVE 🚨")
    print("============================================================\n")
    print("INFO: Application startup complete.")
    asyncio.create_task(global_intelligence_processing_loop())

async def global_intelligence_processing_loop():
    while True:
        await asyncio.sleep(1.2) 
        if connected_dashboard_sockets:
            plate = random.choice(BLACK_LISTED_WATCHLIST)
            node_info = random.choice(INDIA_STATES_NODES)
            cam_label = f"CAM_{node_info['state']}_{node_info['city'].upper()}"
            
            alert_payload = {
                "state_name": node_info['state'],
                "city_name": node_info['city'],
                "junction_name": node_info['junction'],
                "camera_id": cam_label,
                "license_plate": plate,
                "timestamp": time.strftime('%X'),
                "pts_clock": time.time()
            }
            
            for socket in connected_dashboard_sockets:
                try:
                    await socket.send_text(json.dumps(alert_payload))
                except Exception:
                    pass

@app.websocket("/ws/telemetry")
async def websocket_telemetry_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected_dashboard_sockets.append(websocket)
    print(f"[+] Command Center Dashboard Browser Window Connected to Live Socket Pipe.")
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        connected_dashboard_sockets.remove(websocket)
        print("[-] Command Center Dashboard Browser Disconnected.")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
