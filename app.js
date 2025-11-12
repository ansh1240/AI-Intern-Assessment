import React, { useState, useEffect } from "react";
import Papa from "papaparse";

export default function App() {
  const [data, setData] = useState([]);
  const [search, setSearch] = useState("");

  // Load CSV data
  const loadCSV = () => {
    Papa.parse("/web_summary.csv", {
      download: true,
      header: true,
      complete: (results) => {
        setData(results.data);
      },
    });
  };

  useEffect(() => {
    loadCSV();
  }, []);

  // Filter data based on search term
  const filteredData = data.filter(
    (row) =>
      row.title?.toLowerCase().includes(search.toLowerCase()) ||
      row.description?.toLowerCase().includes(search.toLowerCase()) ||
      row.summary?.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <div style={{ padding: "20px", fontFamily: "Arial" }}>
      <h2>🌐 Web Summary Viewer</h2>

      <input
        type="text"
        placeholder="🔍 Search..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        style={{ padding: "8px", width: "60%", marginRight: "10px" }}
      />

      <button onClick={loadCSV} style={{ padding: "8px 12px" }}>
        🔄 Refresh
      </button>

      <table border="1" cellPadding="8" cellSpacing="0" style={{ marginTop: "20px", width: "100%" }}>
        <thead style={{ backgroundColor: "#f2f2f2" }}>
          <tr>
            <th>URL</th>
            <th>Title</th>
            <th>Description</th>
            <th>Summary</th>
          </tr>
        </thead>
        <tbody>
          {filteredData.map((row, i) => (
            <tr key={i}>
              <td><a href={row.url} target="_blank" rel="noreferrer">{row.url}</a></td>
              <td>{row.title}</td>
              <td>{row.description}</td>
              <td>{row.summary}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
