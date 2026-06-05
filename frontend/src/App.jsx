import React, { useState } from 'react'
import QueryInterface from './components/QueryInterface'
import ResultsDisplay from './components/ResultsDisplay'
import ApprovalGate from './components/ApprovalGate'
import AuditLog from './components/AuditLog'
import Header from './components/Header'
import './styles/App.css'

function App() {
  const [activeTab, setActiveTab] = useState('query')
  const [queryResult, setQueryResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [auditLog, setAuditLog] = useState([])

  const handleQuery = async (question) => {
    setLoading(true)
    setError(null)
    try {
      const response = await fetch('/api/v1/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question }),
      })

      if (!response.ok) {
        throw new Error('Failed to query compliance agent')
      }

      const data = await response.json()
      setQueryResult(data)
      
      // Add to audit log
      setAuditLog([data, ...auditLog].slice(0, 50))
      
      // Auto switch to results tab
      setActiveTab('results')
    } catch (err) {
      setError(err.message || 'An error occurred')
      setActiveTab('query')
    } finally {
      setLoading(false)
    }
  }

  const handleApproval = async (queryId, approved) => {
    try {
      const response = await fetch('/api/v1/approval', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          query_id: queryId,
          approved,
          reviewed_by: 'admin',
        }),
      })

      if (!response.ok) {
        throw new Error('Failed to submit approval')
      }

      // Update query result status
      if (queryResult && queryResult.query_id === queryId) {
        setQueryResult({
          ...queryResult,
          approval_status: approved ? 'approved' : 'rejected',
        })
      }
    } catch (err) {
      setError(err.message || 'Failed to submit approval')
    }
  }

  return (
    <div className="app">
      <Header />
      
      <div className="container">
        <div className="tabs">
          <button
            className={`tab-button ${activeTab === 'query' ? 'active' : ''}`}
            onClick={() => setActiveTab('query')}
          >
            🔍 Query
          </button>
          <button
            className={`tab-button ${activeTab === 'results' ? 'active' : ''}`}
            onClick={() => setActiveTab('results')}
            disabled={!queryResult}
          >
            📊 Results
          </button>
          <button
            className={`tab-button ${activeTab === 'approval' ? 'active' : ''}`}
            onClick={() => setActiveTab('approval')}
            disabled={!queryResult || queryResult.approval_status === 'approved'}
          >
            ✓ Approval
          </button>
          <button
            className={`tab-button ${activeTab === 'audit' ? 'active' : ''}`}
            onClick={() => setActiveTab('audit')}
          >
            📋 Audit Log
          </button>
        </div>

        <div className="content">
          {error && (
            <div className="error-message">
              <strong>Error:</strong> {error}
              <button onClick={() => setError(null)}>×</button>
            </div>
          )}

          {activeTab === 'query' && (
            <QueryInterface 
              onQuery={handleQuery}
              loading={loading}
            />
          )}

          {activeTab === 'results' && queryResult && (
            <ResultsDisplay result={queryResult} />
          )}

          {activeTab === 'approval' && queryResult && (
            <ApprovalGate
              result={queryResult}
              onApprove={(approved) => handleApproval(queryResult.query_id, approved)}
            />
          )}

          {activeTab === 'audit' && (
            <AuditLog logs={auditLog} />
          )}
        </div>
      </div>
    </div>
  )
}

export default App
