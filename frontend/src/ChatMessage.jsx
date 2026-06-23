function ChatMessage({ sender, text }) {
  return (
    <div
      style={{
        padding: "10px",
        margin: "10px",
        borderRadius: "10px",
        backgroundColor:
          sender === "agent" ? "#e8f5e9" : "#e3f2fd",
      }}
    >
      <strong>{sender.toUpperCase()}</strong>

      <p>{text}</p>
    </div>
  );
}

export default ChatMessage;