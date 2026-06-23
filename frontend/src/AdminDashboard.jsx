import { useEffect, useState } from "react";

function AdminDashboard() {
  const [logs, setLogs] = useState([]);

  useEffect(() => {
  const fetchLogs = () => {
    fetch("http://127.0.0.1:8000/refund-logs")
      .then((res) => res.json())
      .then((data) => setLogs(data))
      .catch((err) => console.error(err));
  };

  fetchLogs();

  const interval = setInterval(fetchLogs, 2000);

  return () => clearInterval(interval);
}, []);

  return (
    <div style={{ marginTop: "40px" }}>
      <h2>Admin Dashboard</h2>

      {/* Dashboard Metrics */}
      <div
        style={{
          display: "flex",
          justifyContent: "center",
          gap: "20px",
          marginBottom: "20px",
          flexWrap: "wrap",
        }}
      >
        <div
          style={{
            padding: "15px",
            border: "1px solid #ddd",
            borderRadius: "8px",
            minWidth: "150px",
          }}
        >
          <h3>Total Requests</h3>
          <p>{logs.length}</p>
        </div>

        <div
          style={{
            padding: "15px",
            border: "1px solid #ddd",
            borderRadius: "8px",
            minWidth: "150px",
          }}
        >
          <h3>Approved</h3>
          <p>
            {
              logs.filter(
                (log) => log.decision === "approved"
              ).length
            }
          </p>
        </div>

        <div
          style={{
            padding: "15px",
            border: "1px solid #ddd",
            borderRadius: "8px",
            minWidth: "150px",
          }}
        >
          <h3>Rejected</h3>
          <p>
            {
              logs.filter(
                (log) => log.decision === "rejected"
              ).length
            }
          </p>
        </div>

        <div
          style={{
            padding: "15px",
            border: "1px solid #ddd",
            borderRadius: "8px",
            minWidth: "150px",
          }}
        >
          <h3>Manual Review</h3>
          <p>
            {
              logs.filter(
                (log) => log.decision === "manual_review"
              ).length
            }
          </p>
        </div>
      </div>

      {/* Refund History Table */}
      <table
        border="1"
        cellPadding="10"
        style={{
          margin: "0 auto",
          borderCollapse: "collapse",
        }}
      >
        <thead>
          <tr>
            <th>Customer ID</th>
            <th>Order ID</th>
            <th>Decision</th>
          </tr>
        </thead>

        <tbody>
          {logs.map((log, index) => (
            <tr key={index}>
              <td>{log.customer_id}</td>
              <td>{log.order_id}</td>
              <td>{log.decision}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default AdminDashboard;