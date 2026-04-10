import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [activeTab, setActiveTab] = useState('extract'); // 'extract' or 'query'
  const [prompt, setPrompt] = useState('');
  const [question, setQuestion] = useState('');
  const [extractedData, setExtractedData] = useState(null);
  const [answer, setAnswer] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const API_BASE_URL = 'http://127.0.0.1:8000/api';

  const handleExtract = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.post(`${API_BASE_URL}/extract/`, { prompt });
      setExtractedData(response.data.data);
      setPrompt('');
    } catch (err) {
      setError(err.response?.data?.error || 'An error occurred during extraction.');
    } finally {
      setLoading(false);
    }
  };

  const handleQuery = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await axios.post(`${API_BASE_URL}/query/`, { question });
      setAnswer(response.data.answer);
    } catch (err) {
      setError(err.response?.data?.error || 'An error occurred during query.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>LLM Data Synthesizer</h1>
        <p>Extract structured insights from raw text & Query your knowledge base.</p>
      </header>

      <div className="card">
        <div className="tabs">
          <button 
            className={`tab ${activeTab === 'extract' ? 'active' : ''}`}
            onClick={() => setActiveTab('extract')}>
            Extract Data
          </button>
          <button 
            className={`tab ${activeTab === 'query' ? 'active' : ''}`}
            onClick={() => setActiveTab('query')}>
            Query Data
          </button>
        </div>

        <div className="tab-content">
          {activeTab === 'extract' && (
            <div className="extract-section">
              <label>Unstructured Input Prompt</label>
              <textarea 
                placeholder="e.g. John Doe just purchased 4 monitors for $500 each today."
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
              />
              <button className="primary-btn" onClick={handleExtract} disabled={loading || !prompt}>
                {loading ? 'Processing...' : 'Extract & Save'}
              </button>

              {extractedData && (
                <div className="result-box">
                  <h3>Structured Output (Saved to JSON)</h3>
                  <pre>{JSON.stringify(extractedData, null, 2)}</pre>
                </div>
              )}
            </div>
          )}

          {activeTab === 'query' && (
            <div className="query-section">
              <label>Ask a question based on stored data</label>
              <textarea 
                placeholder="e.g. What is the total revenue from monitors?"
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
              />
              <button className="primary-btn" onClick={handleQuery} disabled={loading || !question}>
                {loading ? 'Analyzing...' : 'Ask AI'}
              </button>

              {answer && (
                <div className="result-box AI-answer">
                  <h3>AI Answer</h3>
                  <p>{answer}</p>
                </div>
              )}
            </div>
          )}

          {error && <div className="error-box">{error}</div>}
        </div>
      </div>
    </div>
  );
}

export default App;
