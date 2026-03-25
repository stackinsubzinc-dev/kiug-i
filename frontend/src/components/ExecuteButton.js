import React, { useState } from 'react';
import { FaRocket } from 'react-icons/fa';

function ExecuteButton({ onExecute, loading }) {
  const [idea, setIdea] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (idea.trim()) {
      onExecute(idea);
    }
  };

  return (
    <div className="execute-section">
      <form onSubmit={handleSubmit} className="execute-form">
        <div className="form-group">
          <label htmlFor="idea-input">Enter Your Business Idea:</label>
          <input
            id="idea-input"
            type="text"
            placeholder="e.g., AI tools for small business owners"
            value={idea}
            onChange={(e) => setIdea(e.target.value)}
            disabled={loading}
            className="idea-input"
          />
        </div>

        <button
          type="submit"
          disabled={loading || !idea.trim()}
          className={`execute-btn ${loading ? 'loading' : ''}`}
        >
          <FaRocket /> {loading ? 'Generating...' : 'Execute Idea'}
        </button>
      </form>

      <div className="execute-info">
        <p>💡 Describe your idea. We'll generate a complete business package:</p>
        <ul>
          <li>✅ Product name & description</li>
          <li>✅ Stripe payment link</li>
          <li>✅ Social media content</li>
          <li>✅ Landing page copy</li>
        </ul>
      </div>
    </div>
  );
}

export default ExecuteButton;
