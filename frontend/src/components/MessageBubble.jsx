import React from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

function MessageBubble({ message }) {
  const isUser = message.sender === "user";

  return (
    <div
      style={{
        display: "flex",
        justifyContent: isUser ? "flex-end" : "flex-start",
        padding: "10px",
      }}
    >
      <div
        style={{
          backgroundColor: isUser ? "#007bff" : "#2d2d2d",
          color: "white",
          padding: "12px 16px",
          borderRadius: "18px",
          maxWidth: "70%",
        }}
      >
        {isUser ? (
          message.text
        ) : (
          <ReactMarkdown remarkPlugins={[remarkGfm]}>
            {message.text}
          </ReactMarkdown>
        )}
      </div>
    </div>
  );
}

export default MessageBubble;
