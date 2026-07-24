import { useState } from "react";

// Displays the AI-generated product copy and offers a copy-to-clipboard action.
export default function ResultCard({ result }) {
  const [copied, setCopied] = useState(false);

  // Build a plain-text version of the result for the clipboard.
  const buildPlainText = () => {
    const features = result.key_features.map((f) => `• ${f}`).join("\n");
    return [
      `Title: ${result.title}`,
      "",
      `Description: ${result.description}`,
      "",
      `Tagline: ${result.tagline}`,
      "",
      "Key Features:",
      features,
    ].join("\n");
  };

  const handleCopy = async () => {
    await navigator.clipboard.writeText(buildPlainText());
    setCopied(true);
    setTimeout(() => setCopied(false), 2000); // reset label after 2s
  };

  return (
    <div className="result-card">
      <div className="result-header">
        <h2>Generated Copy</h2>
        <button className="copy-btn" onClick={handleCopy}>
          {copied ? "Copied!" : "Copy to Clipboard"}
        </button>
      </div>

      <div className="result-block">
        <span className="label">Product Title</span>
        <h3 className="title">{result.title}</h3>
      </div>

      <div className="result-block">
        <span className="label">Product Description</span>
        <p>{result.description}</p>
      </div>

      <div className="result-block">
        <span className="label">Marketing Tagline</span>
        <p className="tagline">“{result.tagline}”</p>
      </div>

      <div className="result-block">
        <span className="label">Key Features</span>
        <ul className="features">
          {result.key_features.map((f, i) => (
            <li key={i}>{f}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}
