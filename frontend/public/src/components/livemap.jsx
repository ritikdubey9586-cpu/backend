import React, { useEffect, useRef } from 'react';

function LiveMap({ routeHistory }) {
    const mapRef = useRef(null);
    const mapInstance = useRef(null);
    const markersGroup = useRef(null);
    const polylineInstance = useRef(null);

    // 🟢 Dynamically inject open-source Leaflet styles and scripts directly to prevent dependency breakage
    useEffect(() => {
        if (!document.getElementById('leaflet-css')) {
            const css = document.createElement('link');
            css.id = 'leaflet-css';
            css.rel = 'stylesheet';
            css.href = 'https://unpkg.com';
            document.head.appendChild(css);
        }

        if (!document.getElementById('leaflet-js')) {
            const script = document.createElement('script');
            script.id = 'leaflet-js';
            script.src = 'https://unpkg.com';
            script.onload = initializeMapMatrix;
            document.body.appendChild(script);
        } else if (window.L) {
            initializeMapMatrix();
        }

        return () => {
            if (mapInstance.current) {
                mapInstance.current.remove();
                mapInstance.current = null;
            }
        };
    }, []);

    const initializeMapMatrix = () => {
        if (mapInstance.current || !window.L) return;

        // 🟢 Centered around Gujarat coordination center grid maps (Ahmedabad/Gandhinagar region)
        mapInstance.current = window.L.map(mapRef.current, {
            center: [23.0225, 72.5714],
            zoom: 7,
            zoomControl: false,
            attributionControl: false
        });

        // Dark cyber theme open-source tile layer matching your hacker theme
        window.L.tileLayer('https://{s}://{z}/{x}/{y}{r}.png', {
            maxZoom: 19
        }).addTo(mapInstance.current);

        markersGroup.current = window.L.layerGroup().addTo(mapInstance.current);
        polylineInstance.current = window.L.polyline([], {
            color: '#ff0055',
            weight: 4,
            opacity: 0.8,
            dashArray: '5, 10'
        }).addTo(mapInstance.current);
    };

    // 🟢 Step 4 & 7 Compliance: Trace vehicle location history vectors over maps automatically
    useEffect(() => {
        if (!window.L || !mapInstance.current || !routeHistory || routeHistory.length === 0) return;

        // Clean previous vector markers layers
        markersGroup.current.clearLayers();

        // Coordinates matrix matching the 13 cities array inside your grid network profiles
        const coordinateLookup = {
            "Surat": [21.1702, 72.8311],
            "Ahmedabad": [23.0225, 72.5714],
            "Vadodara": [22.3072, 73.1812],
            "Rajkot": [22.3039, 70.8022],
            "Gandhinagar": [23.2156, 72.6369],
            "Mumbai": [19.0760, 72.8777],
            "Pune": [18.5204, 73.8567],
            "Delhi": [28.6139, 77.2090],
            "Bengaluru": [12.9716, 77.5946],
            "Lucknow": [26.8467, 80.9462],
            "Jaipur": [26.9124, 75.7873],
            "Patna": [25.5941, 85.1376],
            "Amritsar": [31.6340, 74.8723]
        };

        const activeCoordinatesPath = [];

        routeHistory.forEach((log, index) => {
            const locCoords = coordinateLookup[log.city] || [23.0225, 72.5714];
            activeCoordinatesPath.push(locCoords);

            const customMarkerIcon = window.L.divIcon({
                className: 'custom-cyber-node',
                html: `<div style="background: ${index === routeHistory.length - 1 ? '#ff0055' : '#00ff55'}; width: 12px; height: 12px; border-radius: 50%; border: 2px solid #fff; box-shadow: 0 0 10px rgba(0,255,85,0.8);"></div>`,
                iconSize: [12, 12]
            });

            // Bind high-performance telemetry properties to interactive leaf layers
            const marker = window.L.marker(locCoords, { icon: customMarkerIcon })
                .bindPopup(`
                    <div style="background: #1e293b; color: #00ff55; font-family: monospace; padding: 5px; font-size: 11px;">
                        <b style="color: #ff0055;">📍 INTERCEPT DETECTED</b><br/>
                        <b>NODE:</b> ${log.camera_id}<br/>
                        <b>PTS:</b> ${log.pts} ms<br/>
                        <b>TIME:</b> ${log.timestamp}
                    </div>
                `);

            markersGroup.current.addLayer(marker);
        });

        // Update active polyline tracking layer paths
        polylineInstance.current.setLatLngs(activeCoordinatesPath);

        // Auto-center map on latest target vector trace point
        if (activeCoordinatesPath.length > 0) {
            const latestPoint = activeCoordinatesPath[activeCoordinatesPath.length - 1];
            mapInstance.current.setView(latestPoint, 8);
        }

    }, [routeHistory]);

    return (
        <div style={{ width: '40%', height: '100%', border: '1px solid rgba(0, 255, 85, 0.3)', background: 'rgba(0, 255, 85, 0.01)', position: 'relative' }}>
            <div style={{ position: 'absolute', top: '10px', left: '10px', zIndex: 1000, background: '#02040a', border: '1px solid #00ff55', padding: '6px 12px', fontSize: '11px', fontWeight: 'bold' }}>
                📡 LIVE GIS OVERLAY MANAGER (OPEN-SOURCE LEAFLET)
            </div>
            <div ref={mapRef} style={{ width: '100%', height: '100%', background: '#050811' }} />
        </div>
    );
}

export default LiveMap;
