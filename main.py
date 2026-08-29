from fastapi import FastAPI, Request, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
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

# FIX: Root HTTP endpoint to prevent 404 errors
@app.get("/")
async def root_gateway_status():
    return {
        "status": "ACTIVE",
        "gateway": "KAWACH-SENTINEL CENTRAL CENTRAL GATEWAY",
        "websocket_stream": "/ws/telemetry",
        "live_dashboard": "/dashboard"
    }

# OPTIONAL: Interactive Browser Dashboard to visualize the live alerts
@app.get("/dashboard", response_class=HTMLResponse)
async def get_dashboard():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Kawach-Sentinel Dashboard</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #0b0f19; color: #e2e8f0; padding: 20px; }
            h1 { color: #ef4444; border-bottom: 2px solid #ef4444; padding-bottom: 10px; }
            #alerts { display: flex; flex-direction: column; gap: 10px; margin-top: 20px; }
            .alert-card { background: #1e293b; padding: 15px; border-left: 5px solid #ef4444; border-radius: 4px; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
            .plate { font-size: 1.2em; font-weight: bold; color: #f59e0b; }
            .meta { color: #94a3b8; font-size: 0.9em; margin-top: 5px; }
        </style>
    </head>
    <body>
        <h1>🚨 KAWACH-SENTINEL: Pan-India Live Alerts</h1>
        <div id="status">Connecting to live intelligence feed...</div>
        <div id="alerts"></div>

        <script>
            const ws = new WebSocket(`ws://${window.location.host}/ws/telemetry`);
            const statusDiv = document.getElementById('status');
            const alertsDiv = document.getElementById('alerts');

            ws.onopen = () => { statusDiv.innerHTML = "🟢 Connected to Live Socket Pipe."; statusDiv.style.color = "#10b981"; };
            ws.onclose = () => { statusDiv.innerHTML = "🔴 Disconnected from Gateway."; statusDiv.style.color = "#ef4444"; };
            
            ws.onmessage = (event) => {
                const data = JSON.parse(event.data);
                const card = document.createElement('div');
                card.className = 'alert-card';
                card.innerHTML = `
                    <div>CRITICAL MATCH DETECTED: <span class="plate">${data.license_plate}</span></div>
                    <div class="meta">
                        <strong>Location:</strong> ${data.junction_name}, ${data.city_name} (${data.state_name}) | 
                        <strong>Camera:</strong> ${data.camera_id} | 
                        <strong>Time:</strong> ${data.timestamp}
                    </div>
                `;
                alertsDiv.insertBefore(card, alertsDiv.firstChild);
            };
        </script>
    </body>
    </html>
    """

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
            
            # Use list copy to avoid iteration size mutation bugs during disconnects
            for socket in list(connected_dashboard_sockets):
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
        if websocket in connected_dashboard_sockets:
            connected_dashboard_sockets.remove(websocket)
        print("[-] Command Center Dashboard Browser Disconnected.")

if __name__ == "__main__":
    # Ensure this script file is named main.py to match "main:app"
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
