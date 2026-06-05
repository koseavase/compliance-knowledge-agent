import React from 'react'
import '../styles/ResultsDisplay.css'

function ResultsDisplay({ result }) {
  const getConfidenceColor = (score) => {
    if (score >= 0.8) return 'high'
    if (score >= 0.6) return 'medium'
    return 'low'
  }

  const formatConfidence = (score) => {
    return `${Math.round(score * 100)}%`
  }

  return (
    <div className="results-display">
      <div className="query-section">
        <h3>Your Question</h3>
        <p className="query-text">{result.question}</p>
        <div className="query-meta">
          <span className="query-id">ID: {result.query_id.slice(0, 8)}...</span>
        </div>
      </div>

      <div className="answer-section">
        <h3>Answer</h3>
        <div className="answer-box">
          <p>{result.answer}</p>
        </div>
      </div>

      <div className="confidence-section">
        <h3>Confidence Score</h3>
        <div className={`confidence-box ${getConfidenceColor(result.confidence_score)}`}>
          <div className="confidence-bar">
            <div
              className="confidence-fill"
              style={{ width: `${result.confidence_score * 100}%` }}
            ></div>
          </div>
          <div className="confidence-text">
            <span className="confidence-value">
              {formatConfidence(result.confidence_score)}
            </span>
            <span className="confidence-label">
              {result.confidence_score >= 0.8 ? 'High Confidence' : 
               result.confidence_score >= 0.6 ? 'Medium Confidence' : 
               'Low Confidence'}
            </span>
          </div>
        </div>
      </div>

      <div className="approval-section">
        <h3>Approval Status</h3>
        <div className={`status-badge ${result.approval_status}`}>
          {result.approval_status === 'approved' && '✓ Approved'}
          {result.approval_status === 'pending' && '⏳ Pending Review'}
          {result.approval_status === 'rejected' && '✗ Rejected'}
        </div>
      </div>

      {result.citations && result.citations.length > 0 && (
        <div className="citations-section">
          <h3>Citations & References</h3>
          <div className="citations-list">
            {result.citations.map((citation, index) => (
              <div key={index} className="citation-item">
                <div className="citation-header">
                  <span className="citation-number">#{index + 1}</span>
                  {citation.confidence && (
                    <span className="citation-confidence">
                      Confidence: {Math.round(citation.confidence * 100)}%
                    </span>
                  )}
                </div>
                <p className="citation-text">{citation.text || citation}</p>
                {citation.section && (
                  <span className="citation-section">
                    Source: {citation.section}
                  </span>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {result.source_documents && result.source_documents.length > 0 && (
        <div className="sources-section">
          <h3>Source Documents</h3>
          <ul className="sources-list">
            {result.source_documents.map((doc, index) => (
              <li key={index}>{doc}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

export default ResultsDisplay
