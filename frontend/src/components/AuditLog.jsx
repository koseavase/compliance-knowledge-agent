import React, { useState } from 'react'
import '../styles/AuditLog.css'

function AuditLog({ logs }) {
  const [expandedLog, setExpandedLog] = useState(null)

  const formatDate = (timestamp) => {
    return new Date(timestamp).toLocaleString()
  }

  const getStatusBadgeClass = (status) => {
    switch (status) {
      case 'approved':
        return 'status-approved'
      case 'rejected':
        return 'status-rejected'
      case 'pending':
        return 'status-pending'
      default:
        return ''
    }
  }

  return (
    <div className="audit-log">
      <div className="audit-header">
        <h2>Audit Log</h2>
        <p>Query history and compliance tracking ({logs.length} total queries)</p>
      </div>

      {logs.length === 0 ? (
        <div className="empty-state">
          <p>No queries yet. Submit a question to start.</p>
        </div>
      ) : (
        <div className="audit-table">
          <div className="table-header">
            <div className="col-query">Query</div>
            <div className="col-confidence">Confidence</div>
            <div className="col-status">Status</div>
            <div className="col-actions">Actions</div>
          </div>

          <div className="table-body">
            {logs.map((log, index) => (
              <div key={index} className="table-row">
                <div className="col-query">
                  <div className="query-text">{log.question}</div>
                  <div className="query-id">ID: {log.query_id.slice(0, 12)}...</div>
                </div>
                <div className="col-confidence">
                  <div className="confidence-badge">
                    {Math.round(log.confidence_score * 100)}%
                  </div>
                </div>
                <div className="col-status">
                  <span className={`status-badge ${getStatusBadgeClass(log.approval_status)}`}>
                    {log.approval_status}
                  </span>
                </div>
                <div className="col-actions">
                  <button
                    className="expand-button"
                    onClick={() =>
                      setExpandedLog(expandedLog === index ? null : index)
                    }
                  >
                    {expandedLog === index ? '▼' : '▶'} Details
                  </button>
                </div>

                {expandedLog === index && (
                  <div className="expanded-details">
                    <div className="detail-section">
                      <h4>Question</h4>
                      <p>{log.question}</p>
                    </div>
                    <div className="detail-section">
                      <h4>Answer</h4>
                      <p>{log.answer}</p>
                    </div>
                    <div className="detail-section">
                      <h4>Details</h4>
                      <ul className="detail-list">
                        <li>
                          <strong>Query ID:</strong> {log.query_id}
                        </li>
                        <li>
                          <strong>Confidence:</strong> {Math.round(log.confidence_score * 100)}%
                        </li>
                        <li>
                          <strong>Status:</strong> {log.approval_status}
                        </li>
                        <li>
                          <strong>Documents Retrieved:</strong> {log.source_documents?.length || 0}
                        </li>
                        <li>
                          <strong>Citations:</strong> {log.citations?.length || 0}
                        </li>
                      </ul>
                    </div>
                    {log.citations && log.citations.length > 0 && (
                      <div className="detail-section">
                        <h4>Citations</h4>
                        <ul className="citations-list">
                          {log.citations.map((citation, idx) => (
                            <li key={idx}>{citation.text || citation}</li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      <div className="audit-stats">
        <h3>Statistics</h3>
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-value">{logs.length}</div>
            <div className="stat-label">Total Queries</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">
              {logs.filter((l) => l.approval_status === 'approved').length}
            </div>
            <div className="stat-label">Approved</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">
              {logs.filter((l) => l.approval_status === 'pending').length}
            </div>
            <div className="stat-label">Pending</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">
              {logs.length > 0
                ? Math.round(
                    (logs.reduce((sum, l) => sum + l.confidence_score, 0) /
                      logs.length) *
                      100
                  )
                : 0}
              %
            </div>
            <div className="stat-label">Avg Confidence</div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AuditLog
