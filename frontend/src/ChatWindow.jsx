import ChatMessage from "./ChatMessage";

function ChatWindow({ messages }) {
  return (
    <div
      style={{
        width: "70%",
        margin: "auto",
        marginTop: "30px",
        border: "1px solid gray",
        padding: "20px",
        borderRadius: "10px",
      }}
    >
      <h2>Customer Chat</h2>

      {messages.map((msg, index) => (
        <ChatMessage
          key={index}
          sender={msg.sender}
          text={msg.text}
        />
      ))}
    </div>
  );
}

export default ChatWindow;