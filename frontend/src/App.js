import React, { useState } from 'react';
import ExecuteButton from './components/ExecuteButton';
import ResultsDisplay from './components/ResultsDisplay';
import './App.css';

function App() {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleExecute = async (idea) => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch('http://localhost:8000/api/agents/execute', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ idea }),
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.statusText}`);
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      setError(err.message || 'Failed to execute idea');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>🚀 FiiLTHY</h1>
        <p>AI-Powered Business Platform - Generate Sellable Products in One Click</p>
      </header>

      <main className="app-main">
        <ExecuteButton onExecute={handleExecute} loading={loading} />
        
        {error && (
          <div className="error-box">
            <h3>❌ Error</h3>
            <p>{error}</p>
          </div>
        )}

        {results && (
          <ResultsDisplay data={results} />
        )}
      </main>

      <footer className="app-footer">
        <p>FiiLTHY © 2024 - Turning Ideas Into Revenue</p>
      </footer>
    </div>
  );
}

export default App;
