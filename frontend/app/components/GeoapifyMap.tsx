"use client";

import React, { useEffect } from "react";
import L from "leaflet";
import "leaflet/dist/leaflet.css";
import axios from "axios";

// ✅ Fix for missing default marker icons in Leaflet + Next.js
import iconRetinaUrl from "leaflet/dist/images/marker-icon-2x.png";
import iconUrl from "leaflet/dist/images/marker-icon.png";
import shadowUrl from "leaflet/dist/images/marker-shadow.png";

delete (L.Icon.Default.prototype as any)._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl,
  iconUrl,
  shadowUrl,
});

export default function GeoapifyMap() {
  useEffect(() => {
    // Create the map
    const map = L.map("map").setView([17.4474, 78.3915], 12);

    // ✅ Add Geoapify tile layer
    L.tileLayer(
      `https://maps.geoapify.com/v1/tile/osm-bright/{z}/{x}/{y}.png?apiKey=${process.env.NEXT_PUBLIC_GEOAPIFY_KEY}`,
      {
        attribution:
          '© OpenStreetMap contributors | Powered by <a href="https://www.geoapify.com/">Geoapify</a>',
      }
    ).addTo(map);

    // ✅ Handle map clicks → send coordinates to backend
    map.on("click", async (e: any) => {
      const { lat, lng } = e.latlng;
      L.marker([lat, lng]).addTo(map);

      try {
        const apiBase =
          typeof window !== "undefined" && window.location.hostname === "localhost"
            ? "http://localhost:8000"
            : process.env.NEXT_PUBLIC_API_BASE || "http://backend:8000";

        const res = await axios.post(`${apiBase}/predict/`, { lat, lng });
        alert(`Predicted price: ₹${res.data.predicted_price}\nStatus: ${res.data.status}`);
      } catch (error) {
        console.error("Prediction request failed:", error);
        alert("⚠️ Could not reach backend. Check network or API_BASE URL.");
      }
    });

    // Cleanup
    return () => {
      map.remove();
    };
  }, []);

  return (
    <div
      id="map"
      style={{
        height: "70vh",
        width: "100%",
        borderRadius: 8,
        marginTop: "10px",
      }}
    ></div>
  );
}

