import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './app';

// 🟢 Initializing the high-performance react virtual DOM engine root context
const rootNodeElement = document.getElementById('root');

if (rootNodeElement) {
    const centralRootContext = ReactDOM.createRoot(rootNodeElement);
    centralRootContext.render(
        <React.StrictMode>
            <App />
        </React.StrictMode>
    );
    console.log("[+] KAWACH-SENTINEL: Frontend UI Hub Context Root Deployed Successfully.");
} else {
    console.error("[-] Critical Execution Failure: Mounting context layer target element '#root' was not detected inside the DOM structure.");
}
