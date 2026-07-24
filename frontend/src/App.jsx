import { useState } from "react";
import { generateDescription } from "./api";
import Loader from "./components/Loader";
import ResultCard from "./components/ResultCard";

// Predefined categories for the dropdown.
const CATEGORIES = [
  "Electronics",
  "Clothing & Apparel",
  "Home & Kitchen",
  "Beauty & Personal Care",
  "Sports & Outdoors",
  "Toys & Games",
  "Books & Stationery",
  "Food & Beverage",
  "Health & Wellness",
  "Other",
];

export default function App() {
  // Form state
  const [productName, setProductName] = useState("");
  const [category, setCategory] = useState(CATEGORIES[0]);
  const [features, setFeatures] = useState("");

  // Async state
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();

    // Basic client-side validation.
    if (!productName.trim() || !features.trim()) {
      setError("Please fill in the product name and features.");
      return;
    }

    setError("");
    setResult(null);
    setLoading(true);

    try {
      const data = await generateDescription({ productName, category, features });
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>AI Product Description Generator</h1>
        <p>Generate compelling product copy locally with Ollama + qwen2.5:3b</p>
      </header>

      <main className="container">
        <form className="form-card" onSubmit={handleSubmit}>
          <div className="field">
            <label htmlFor="name">Product Name</label>
            <input
              id="name"
              type="text"
              placeholder="e.g. Wireless Noise-Cancelling Headphones"
              value={productName}
              onChange={(e) => setProductName(e.target.value)}
            />
          </div>

          <div className="field">
            <label htmlFor="category">Product Category</label>
            <select
              id="category"
              value={category}
              onChange={(e) => setCategory(e.target.value)}
            >
              {CATEGORIES.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>
          </div>

          <div className="field">
            <label htmlFor="features">Product Features</label>
            <textarea
              id="features"
              rows="5"
              placeholder="List raw features, one per line or comma separated…"
              value={features}
              onChange={(e) => setFeatures(e.target.value)}
            />
          </div>

          <button className="generate-btn" type="submit" disabled={loading}>
            {loading ? "Generating…" : "Generate"}
          </button>

          {error && <p className="error">{error}</p>}
        </form>

        {loading && <Loader />}
        {result && !loading && <ResultCard result={result} />}
      </main>

      <footer className="footer">
        <p>Runs 100% locally — no cloud APIs, no keys.</p>
      </footer>
    </div>
  );
}
