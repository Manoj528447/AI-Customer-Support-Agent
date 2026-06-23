import ChatWindow from "./ChatWindow";
import AdminDashboard from "./AdminDashboard";
import { useState } from "react";
import "./App.css";

function App() {
  const [customerId, setCustomerId] = useState("");
  const [orderId, setOrderId] = useState("");
  const [result, setResult] = useState(null);
  const [messages, setMessages] = useState([]);
  const [listening, setListening] = useState(false);

  const startVoiceInput = () => {
  const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

  if (!SpeechRecognition) {
    alert("Speech Recognition not supported in this browser");
    return;
  }

  const recognition = new SpeechRecognition();

  recognition.lang = "en-US";
  recognition.continuous = false;
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  setListening(true);

  recognition.onstart = () => {
    console.log("Voice recognition started");
  };

  recognition.onresult = (event) => {
    const text = event.results[0][0].transcript;

    console.log("You said:", text);

    const wordsToNumbers = {
  one: "1",
  two: "2",
  three: "3",
  four: "4",
  five: "5",
  six: "6",
  seven: "7",
  eight: "8",
  nine: "9",
  ten: "10",
};

const lowerText = text.toLowerCase();

let customerMatch =
  lowerText.match(/customer\s+(\d+)/) ||
  lowerText.match(/customer\s+(one|two|three|four|five|six|seven|eight|nine|ten)/);

let orderMatch =
  lowerText.match(/order\s+(\d+)/);

let customerValue = null;
let orderValue = null;

if (customerMatch) {
  customerValue =
    wordsToNumbers[customerMatch[1]] ||
    customerMatch[1];
}

if (orderMatch) {
  orderValue = orderMatch[1];
}

console.log("Customer:", customerValue);
console.log("Order:", orderValue);

if (customerValue && orderValue) {
  setCustomerId(customerValue);
  setOrderId(orderValue);
} else {
  alert(`Could not detect IDs from: ${text}`);
}

    setListening(false);
  };

  recognition.onerror = (event) => {
    console.log("Speech Error:", event.error);
    setListening(false);
  };

  recognition.onend = () => {
    console.log("Voice recognition ended");
    setListening(false);
  };

  recognition.start();
};

  const submitRefund = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:8000/refund-request",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            customer_id: Number(customerId),
            order_id: Number(orderId),
          }),
        }
      );

      const data = await response.json();

      setResult(data);

      setMessages([
        {
          sender: "customer",
          text: `Refund request for Customer ${customerId}, Order ${orderId}`,
        },
        {
          sender: "agent",
          text: `Decision: ${data.decision}\n\nReason: ${data.reason}`,
        },
      ]);
    } catch (error) {
      console.error(error);
      alert("Backend connection failed");
    }
  };

  const getDecisionColor = (decision) => {
    if (decision === "approved") return "#16a34a";
    if (decision === "manual_review") return "#f59e0b";
    if (decision === "rejected") return "#dc2626";
    return "#64748b";
  };

  return (
    <div className="container">
      <div className="card">
        <h1>🤖 AI Customer Support Agent</h1>

        <input
          type="number"
          placeholder="Customer ID"
          value={customerId}
          onChange={(e) => setCustomerId(e.target.value)}
        />

        <input
          type="number"
          placeholder="Order ID"
          value={orderId}
          onChange={(e) => setOrderId(e.target.value)}
        />

        <div
          style={{
            display: "flex",
            gap: "10px",
            justifyContent: "center",
            marginTop: "10px",
          }}
        >
          <button onClick={submitRefund}>
            Submit Refund Request
          </button>

          <button onClick={startVoiceInput}>
            {listening ? "🎙️ Listening..." : "🎤 Voice Input"}
          </button>
        </div>

        {result && (
          <div className="result">
            <h2>Decision Result</h2>

            <div
              style={{
                backgroundColor: getDecisionColor(result.decision),
                color: "white",
                padding: "10px",
                borderRadius: "8px",
                marginBottom: "15px",
                textAlign: "center",
                fontWeight: "bold",
                textTransform: "uppercase",
              }}
            >
              {result.decision}
            </div>

            <p>
              <strong>Reason:</strong> {result.reason}
            </p>

            {result.logs && (
              <>
                <h3>Processing Logs</h3>

                <ul>
                  {result.logs.map((log, index) => (
                    <li key={index}>{log}</li>
                  ))}
                </ul>
              </>
            )}
          </div>
        )}
      </div>

      <ChatWindow messages={messages} />

      <AdminDashboard />
    </div>
  );
}

export default App;