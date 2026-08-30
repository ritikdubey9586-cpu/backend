import React, { useState, useEffect } from 'react';
import StreamGrid from './components/streamgrid';
import AlertBox from './components/alertbox';
import LiveMap from './components/livemap';

function App() {
    // State vectors to hold live alerts and the global network telemetry
    const [alerts, setAlerts] = useState([]);
    const [systemLogs, setSystemLogs] = useState([]);
    const [connectionStatus, setConnectionStatus] = useState("CONNECTING...");
    const [searchQuery, setSearchQuery] = useState("");
    const [trackedVehicleRoute, setTrackedVehicleRoute] = useState([]);

    // WebSocket pipeline initialization to stream hardware PTS metrics from main backend
    useEffect(() => {
        const wsProtocol = window.location.protocol === "https:" ? "wss:" : "ws:";
        const wsUrl = `${wsProtocol}//localhost:8000/ws/telemetry`;
        const ws = new WebSocket(wsUrl);

        ws.onopen = () => {
            setConnectionStatus("ONLINE");
            addSystemLog("SYSTEM", "National Communication Mesh Active. 50+ Heterogeneous Nodes Onboarded.");
        };

        ws.onclose = () => {
            setConnectionStatus("OFFLINE - RECONNECTING");
            addSystemLog("CRITICAL", "Pipeline Severed. Attempting Automatic Mesh Re-routing...");
        };

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            
            // Push incoming real-time network intercept into alerts state array
            setAlerts(prevAlerts => [data, ...prevAlerts.slice(0, 9)]);
            
            // Add technical validation data string to the Ingestion Audit Logs
            addSystemLog(data.state_name, `Node ${data.camera_id} PTS: ${data.pts_clock}ms verified target matrix: ${data.license_plate}`);
            
            // Step 4 & 7 Bonus Requirement: Update route tracking history array
            setTrackedVehicleRoute(prevRoute => [...prevRoute, {
                camera_id: data.camera_id,
                junction: data.junction_name,
                city: data.city_name,
                pts: data.pts_clock,
                timestamp: data.timestamp
            }]);
        };

        return () => ws.close();
    }, []);

    const addSystemLog = (location, message) => {
        const timeStamp = new Date().toLocaleTimeString();
        setSystemLogs(prevLogs => [`[${timeStamp}] [${location}] ${message}`, ...prevLogs.slice(0, 49)]);
    };

    return (
        <div style={{ backgroundColor: '#050811', color: '#00ff55', fontFamily: 'Courier New, monospace', margin: 0, padding: '15px', height: '95vh', overflow: 'hidden' }}>
            <div style={{ display: 'flex', height: '95vh', gap: '15px' }}>
                
                {/* LEFT BLOCK: Control Panel & Live Intercepts */}
                <div style={{ width: '30%', background: 'rgba(0, 255, 85, 0.03)', border: '1px solid #00ff55', padding: '15px', display: 'flex', flexDirection: 'column', justifyContent: 'space-between', boxShadow: '0 0 15px rgba(0, 255, 85, 0.1)' }}>
                    <div>
                        <h2 style={{ textShadow: '0 0 5px #00ff55', borderBottom: '1px solid #00ff55', paddingBottom: '5px', margin: 0 }}>🛡️ KAWACH-SENTINEL</h2>
                        <div style={{ fontSize: '11px', color: '#888', marginTop: '2px' }}>MINISTRY OF HOME AFFAIRS // UNIVERSAL PAN-INDIA AI GATEWAY</div>
                        
                        <h3 style={{ marginTop: '20px', borderBottom: '1px solid #00ff55', paddingBottom: '5px' }}>🚨 NATIONAL LIVE TARGETS</h3>
                        <div style={{ color: connectionStatus === "ONLINE" ? "#00ff55" : "#ff0055", fontSize: '12px', fontWeight: 'bold', marginBottom: '10px' }}>
                            {connectionStatus === "ONLINE" ? "✅ Communication Mesh Active. 50+ Nodes Live." : "⚠️ Re-routing Pipeline..."}
                        </div>
                        
                        <AlertBox alerts={alerts} />
                    </div>
                    
                    <div style={{ display: 'flex', flexDirection: 'column', height: '40%' }}>
                        <h3 style={{ margin: 0, borderBottom: '1px solid #00ff55', paddingBottom: '5px' }}>📋 INGESTION SYSTEM AUDIT</h3>
                        <div style={{ flexGrow: 1, overflowY: 'auto', marginTop: '15px', border: '1px solid rgba(0,255,85,0.2)', padding: '8px', fontSize: '11px', background: '#02040a', color: '#888', height: '180px' }}>
                            {systemLogs.map((log, index) => (
                                <div key={index} dangerouslySetInnerHTML={{ __html: log }} style={{ marginBottom: '4px' }} />
                            ))}
                        </div>
                    </div>
                </div>

                {/* RIGHT BLOCK: Live Viewport Grid & GIS Mapping */}
                <div style={{ width: '70%', border: '1px solid #00ff55', background: '#010409', boxShadow: '0 0 15px rgba(0, 255, 85, 0.1)', padding: '20px', display: 'flex', flexDirection: 'column' }}>
                    <h3 style={{ margin: 0, borderBottom: '1px solid #00ff55', paddingBottom: '5px' }}>🛰️ PAN-INDIA SURVEILLANCE GRID // 50+ LIVE CHANNELS DEPLOYED</h3>
                    
                    <div style={{ display: 'flex', gap: '10px', marginTop: '15px', marginBottom: '15px' }}>
                        <input 
                            type="text" 
                            style={{ flexGrow: 1, background: '#02040a', border: '1px solid #00ff55', padding: '10px', color: '#00ff55', fontFamily: 'Courier New, monospace', fontSize: '14px' }}
                            placeholder="🔍 TYPE NODE, STATE OR JUNCTION (e.g. Surat, Pandesara) AND PRESS ENTER..." 
                            value={searchQuery}
                            onChange={(e) => setSearchQuery(e.target.value)}
                        />
                    </div>
                    
                    <div style={{ display: 'flex', flexGrow: 1, gap: '15px', height: '70%', overflow: 'hidden' }}>
                        <LiveMap routeHistory={trackedVehicleRoute} />
                        <StreamGrid query={searchQuery} activeAlerts={alerts} />
                    </div>
                </div>

            </div>
        </div>
    );
}

export default App;
