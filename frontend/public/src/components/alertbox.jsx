import React from 'react';

function AlertBox({ alerts }) {
    return (
        <div id="live-alerts-container" style={{ maxHeight: '250px', overflowY: 'auto', paddingRight: '5px' }}>
            {alerts.length === 0 ? (
                <div style={{ color: '#666', fontSize: '12px', padding: '10px', textAlign: 'center', border: '1px dashed #333' }}>
                    Awaiting real-time suspect targets footprint...
                </div>
            ) : (
                alerts.map((alert, index) => (
                    <div 
                        key={index} 
                        className="alert-box" 
                        style={{ 
                            border: '2px dashed #ff0055', 
                            background: 'rgba(255, 0, 85, 0.08)', 
                            padding: '12px', 
                            marginTop: '10px', 
                            color: '#ff0055', 
                            boxShadow: '0 0 10px rgba(255,0,85,0.2)',
                            borderRadius: '2px'
                        }}
                    >
                        <div style={{ display: 'flex', justifyContent: 'between', alignItems: 'center', marginBottom: '6px' }}>
                            <span className="badge badge-alert" style={{ background: '#ff0055', color: '#fff', padding: '2px 6px', fontWeight: 'bold', fontSize: '11px' }}>
                                🚨 TARGET INTERCEPTED
                            </span>
                            <span style={{ fontSize: '10px', color: '#888', marginLeft: 'auto' }}>
                                {alert.timestamp}
                            </span>
                        </div>
                        <div style={{ fontFamily: 'Courier New, monospace', fontSize: '12px', lineHeight: '1.5' }}>
                            <b>NODE:</b> <span style={{ color: '#fff' }}>{alert.camera_id}</span><br />
                            <b>LOCATION:</b> <span style={{ color: '#aaa' }}>{alert.junction_name}, {alert.city_name}</span><br />
                            <b>VEHICLE PLATE:</b> <span style={{ fontSize: '14px', fontWeight: 'bold', letterSpacing: '1px', color: '#f59e0b', textShadow: '0 0 5px rgba(245,158,11,0.5)' }}>{alert.license_plate}</span><br />
                            <span style={{ fontSize: '10px', color: '#ff0055', opacity: 0.8 }}>
                                Hardware Time Lock PTS: {alert.pts_clock} ms
                            </span>
                        </div>
                    </div>
                ))
            )}
        </div>
    );
}

export default AlertBox;
