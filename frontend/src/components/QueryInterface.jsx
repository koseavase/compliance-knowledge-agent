import React, { useState } from 'react'
import '../styles/QueryInterface.css'

function QueryInterface({ onQuery, loading }) {
  const [question, setQuestion] = useState('')
  const [jurisdiction, setJurisdiction] = useState('US')

  const handleSubmit = (e) => {
    e.preventDefault()
    if (question.trim()) {
      onQuery(question)
      setQuestion('')
    }
  }

  const exampleQuestions = [
    'What is the maximum wire transfer amount without approval?',
    'What are the data retention policies for customer financial records?',
    'How should suspicious activity be reported internally?',
  ]

  return (
    <div className="query-interface">
      <div className="query-form-section">
        <h2>Ask a Compliance Question</h2>
        
        <form onSubmit={handleSubmit} className="query-form">
          <div className="form-group">
            <label htmlFor="jurisdiction">Jurisdiction:</label>
            <select
              id="jurisdiction"
              value={jurisdiction}
              onChange={(e) => setJurisdiction(e.target.value)}
              disabled={loading}
            >
              <option value="US">United States</option>
              <option value="EU">European Union</option>
              <option value="UK">United Kingdom</option>
              <option value="APAC">Asia Pacific</option>
            </select>
          </div>

          <div className="form-group">
            <label htmlFor="question">Your Question:</label>
            <textarea
              id="question"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Example: What is the maximum wire transfer amount without approval?"
              rows="5"
              disabled={loading}
              className="question-input"
            />
          </div>

          <button
            type="submit"
            disabled={loading || !question.trim()}
            className="submit-button"
          >
            {loading ? '⏳ Processing...' : '🔍 Search Knowledge Base'}
          </button>
        </form>
      </div>

      <div className="example-questions">
        <h3>Example Questions</h3>
        <div className="question-list">
          {exampleQuestions.map((q, index) => (
            <button
              key={index}
              className="example-question"
              onClick={() => {
                setQuestion(q)
              }}
              disabled={loading}
            >
              {q}
            </button>
          ))}
        </div>
      </div>

      {loading && (
        <div className="loading-state">
          <div className="spinner"></div>
          <p>Searching compliance knowledge base...</p>
        </div>
      )}
    </div>
  )
}

export default QueryInterface
