// Simple animated loading indicator shown while the AI generates copy.
export default function Loader() {
  return (
    <div className="loader">
      <div className="spinner" />
      <p className="loader-text">Generating with AI…</p>
    </div>
  );
}
