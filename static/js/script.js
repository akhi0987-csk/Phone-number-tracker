function trackNumber() {
    const number = document.getElementById("number").value;

    fetch('/track', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: `number=${encodeURIComponent(number)}`
    })
    .then(response => response.json())
    .then(data => {
        if (data.error) {
            alert(data.error);
            return;
        }

        document.getElementById("info").classList.remove("hidden");
        document.getElementById("loc").textContent = data.location;
        document.getElementById("prov").textContent = data.service;
        document.getElementById("spam").textContent = data.spam_status || "Safe";

        
        const mapContainer = document.getElementById('map');
        mapContainer.innerHTML = "";

        const map = L.map('map').setView([data.lat, data.lng], 9);

        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
            attribution: '&copy; OpenStreetMap contributors'
        }).addTo(map);

        L.marker([data.lat, data.lng]).addTo(map)
            .bindPopup(data.location)
            .openPopup();
    })
    .catch(error => {
        alert("Error: " + error.message);
    });
}
