import React from 'react';

function StreamGrid({ query, activeAlerts }) {
    // 🟢 52 Real-world Geographic Surveillance Matrix Profiles matching back-end parameters
    const cities = ["Surat", "Ahmedabad", "Vadodara", "Rajkot", "Gandhinagar", "Mumbai", "Pune", "Delhi", "Bengaluru", "Lucknow", "Jaipur", "Patna", "Amritsar"];
    const junctions = ["Pandesara Crossroads Checkpoint", "Kalupur Junction Cam", "Char Rasta Circle", "Main Highway Entry Node", "Income Tax Circle Traffic Cam", "Marine Drive Intercept", "Airport Ring Road", "Railway Station Gate-1", "Silk Board Flyover Cam", "Hazratganj Main Intersection", "Ajmer Road Interception Cam", "Dak Bungalow Chauraha", "Golden Temple Outer Ring"];
    const states = ["GUJARAT", "GUJARAT", "GUJARAT", "GUJARAT", "GUJARAT", "MAHARASHTRA", "MAHARASHTRA", "DELHI", "KARNATAKA", "UTTAR_PRADESH", "RAJASTHAN", "BIHAR", "PUNJAB"];

    const panIndiaNetworkRegistry = [];

    // Loop to compile exactly 52 heterogeneous node arrays matching the frontend layer criteria
    for (let i = 1; i <= 52; i++) {
        let idx = i % cities.length;
        panIndiaNetworkRegistry.push({
            id: `CAM_NODE_${String(i).padStart(2, '0')}`,
            state: states[idx],
            city: cities[idx],
            junction: `${junctions[idx]} - Grid Layer-${Math.ceil(i / cities.length)}`
        });
    }

    // Filter cards dynamically using clean case-insensitive string parsing algorithms
    const cleanQuery = query.toLowerCase().trim();
    const filteredNodes = panIndiaNetworkRegistry.filter(node => {
        return (
            node.id.toLowerCase().includes(cleanQuery) ||
            node.state.toLowerCase().includes(cleanQuery) ||
            node.city.toLowerCase().includes(cleanQuery) ||
            node.junction.toLowerCase().includes(cleanQuery)
        );
    });

    return (
        <div 
            className="state-matrix-grid" 
            style={{ 
                display: 'grid', 
                gridTemplateColumns: 'repeat(2, 1fr)', 
                gap: '15px', 
                flexGrow: 1, 
                overflowY: 'auto', 
                maxHeight: '75vh', 
                paddingRight: '5px' 
            }}
        >
            {filteredNodes.map(node => {
                // Check if this specific node contains an active high-risk interception matches array
                const latestNodeMatch = activeAlerts.find(alert => alert.camera_id === node.id);
                const isUnderThreat = !!latestNodeMatch;

                return (
                    <div 
                        key={node.id}
                        id={`card-${node.id}`}
                        style={{
                            border: isUnderThreat ? '1px solid #ff0055' : '1px solid rgba(0, 255, 85, 0.3)',
                            background: isUnderThreat ? 'rgba(255, 0, 85, 0.07)' : 'rgba(0, 255, 85, 0.01)',
                            padding: '15px',
                            position: 'relative',
                            transition: 'all 0.3s ease',
                            height: 'fit-content',
                            boxShadow: isUnderThreat ? '0 0 20px rgba(255, 0, 85, 0.4)' : 'none'
                        }}
                    >
                        <h3 style={{ margin: 0, fontSize: '14px', color: isUnderThreat ? '#ff0055' : '#00ff55', borderBottom: isUnderThreat ? '1px solid #ff0055' : '1px solid rgba(0,255,85,0.2)', paddingBottom: '4px' }}>
                            📹 {node.id} [{node.state.replace('_', ' ')}]
                        </h3>
                        <div style={{ color: '#00ff55', fontSize: '11px', marginTop: '6px' }}>
                            📍 City: {node.city} | {node.junction}
                        </div>
                        <div style={{ color: '#888', fontSize: '11px', marginTop: '4px' }}>
                            Status: Ingesting Frame Matrix at 30 FPS // RTSP Stream Normal
                        </div>
                        
                        <div className="last-plate" style={{ marginTop: '10px', fontSize: '11px', color: '#666' }}>
                            {isUnderThreat ? (
                                <>
                                    <span style={{ color: '#ff0055', fontWeight: 'bold' }}>⚠️ WATCHLIST DETECTED: {latestNodeMatch.license_plate}</span><br />
                                    <span style={{ color: '#fff', fontSize: '10px' }}>Hardware PTS Lock: {latestNodeMatch.pts_clock} ms</span>
                                </>
                            ) : (
                                "Awaiting suspect targets footprint..."
                            )}
                        </div>
                    </div>
                );
            })}
        </div>
    );
}

export default StreamGrid;
