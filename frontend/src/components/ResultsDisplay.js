import React, { useState } from 'react';
import { FaCopy, FaExternalLinkAlt, FaCheckCircle } from 'react-icons/fa';

function ResultsDisplay({ data }) {
  const [copiedSection, setCopiedSection] = useState(null);

  const copyToClipboard = (text, section) => {
    navigator.clipboard.writeText(text);
    setCopiedSection(section);
    setTimeout(() => setCopiedSection(null), 2000);
  };

  return (
    <div className="results-container">
      <div className="results-header">
        <FaCheckCircle className="success-icon" />
        <h2>Your Complete Business Package is Ready!</h2>
        <p className="generated-time">Generated: {new Date(data.generated_at).toLocaleTimeString()}</p>
      </div>

      {/* Product Section */}
      <section className="result-section product-section">
        <h3>📦 Product</h3>
        <div className="product-card">
          <div className="product-name">{data.product.name}</div>
          <div className="product-price">{data.product.price}</div>
          <p className="product-desc">{data.product.description}</p>
          <div className="features-list">
            <h4>Features:</h4>
            <ul>
              {data.product.features.map((feature, idx) => (
                <li key={idx}>{feature}</li>
              ))}
            </ul>
          </div>
        </div>
      </section>

      {/* Payment Link Section */}
      <section className="result-section payment-section">
        <h3>💳 Payment Link (Stripe Ready)</h3>
        <div className="payment-card">
          <p className="status-badge" style={{ backgroundColor: '#4CAF50' }}>
            ✓ Ready for Approval
          </p>
          <div className="payment-link-container">
            <input
              type="text"
              value={data.payment.link}
              readOnly
              className="payment-input"
            />
            <button
              className="copy-btn"
              onClick={() => copyToClipboard(data.payment.link, 'payment')}
            >
              {copiedSection === 'payment' ? '✓ Copied' : <FaCopy />}
            </button>
            <a
              href={data.payment.link}
              target="_blank"
              rel="noopener noreferrer"
              className="visit-link-btn"
            >
              <FaExternalLinkAlt /> Visit Link
            </a>
          </div>
          <p className="payment-note">
            📝 <strong>Note:</strong> Manual approval required before publishing. This link is Stripe-ready.
          </p>
        </div>
      </section>

      {/* Landing Page Section */}
      <section className="result-section landing-section">
        <h3>🎯 Landing Page Preview</h3>
        <div className="landing-preview">
          <div className="landing-content">
            <h1>{data.landing_page.headline}</h1>
            <h2>{data.landing_page.subheadline}</h2>
            <p>{data.landing_page.body}</p>
            <button className="cta-button">{data.landing_page.cta}</button>
          </div>
          <button
            className="copy-btn landing-copy"
            onClick={() => copyToClipboard(JSON.stringify(data.landing_page, null, 2), 'landing')}
          >
            {copiedSection === 'landing' ? '✓ Copied' : <FaCopy />} Copy JSON
          </button>
        </div>
      </section>

      {/* Social Media Content Section */}
      <section className="result-section content-section">
        <h3>📱 Social Media Content</h3>
        <div className="content-list">
          {data.content.map((post, idx) => (
            <div key={idx} className="content-card">
              <p>{post}</p>
              <button
                className="copy-btn"
                onClick={() => copyToClipboard(post, `content-${idx}`)}
              >
                {copiedSection === `content-${idx}` ? '✓ Copied' : <FaCopy />}
              </button>
            </div>
          ))}
        </div>
      </section>

      {/* JSON Export */}
      <section className="result-section json-section">
        <h3>📄 Full JSON Export</h3>
        <div className="json-container">
          <pre>{JSON.stringify(data, null, 2)}</pre>
          <button
            className="copy-btn json-copy"
            onClick={() => copyToClipboard(JSON.stringify(data, null, 2), 'json')}
          >
            {copiedSection === 'json' ? '✓ Copied' : <FaCopy />} Copy All JSON
          </button>
        </div>
      </section>

      {/* Action Buttons */}
      <section className="result-section actions-section">
        <h3>🎬 Next Steps</h3>
        <div className="action-buttons">
          <button className="action-btn approve">✓ Approve & Publish</button>
          <button className="action-btn edit">✏️ Edit & Regenerate</button>
          <button className="action-btn export">⬇️ Export Package</button>
          <button className="action-btn share">🔗 Share</button>
        </div>
        <p className="action-note">
          ⚠️ All generated content requires manual review before publishing to ensure compliance and brand alignment.
        </p>
      </section>
    </div>
  );
}

export default ResultsDisplay;
