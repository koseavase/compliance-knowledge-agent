import React, { useState } from 'react'
import '../styles/ApprovalGate.css'

function ApprovalGate({ result, onApprove }) {
  const [loading, setLoading] = useState(false)

  const handleApproval = async (approved) => {
    setLoading(true)
    try {
      await onApprove(approved)
    } finally {
      setLoading(false)
    }
  }

  const needsApproval = result.approval_status === 'pending'
  const isApproved = result.approval_status === 'approved'

  return (
    <div className="approval-gate">
      {isApproved && (
        <div className="approval-status approved">
          <div className="status-icon">✓</div>
          <h2>Response Approved</h2>
          <p>This compliance response has been automatically approved and is ready to use.</p>
        </div>
      )}

      {needsApproval && (
        <>
          <div className="approval-notice">
            <div className="notice-icon">⚠️</div>
            <div className="notice-content">
              <h2>Approval Required</h2>
              <p>
                This compliance response has a confidence score of {Math.round(result.confidence_score * 100)}%,
                which is below the auto-approval threshold (80%). Please review the answer and source documents
                before approving.
              </p>
            </div>
          </div>

          <div className="review-summary">
            <h3>Response Summary</h3>
            <div className="summary-item">
              <label>Question:</label>
              <p>{result.question}</p>
            </div>
            <div className="summary-item">
              <label>Answer:</label>
              <p>{result.answer}</p>
            </div>
            <div className="summary-item">
              <label>Confidence Score:</label>
              <p>{Math.round(result.confidence_score * 100)}%</p>
            </div>
            <div className="summary-item">
              <label>Retrieved Documents:</label>
              <ul>
                {result.source_documents?.map((doc, idx) => (
                  <li key={idx}>{doc}</li>
                )) || <li>No documents</li>}
              </ul>
            </div>
          </div>

          <div className="approval-actions">
            <h3>Approval Decision</h3>
            <p>
              As a compliance officer, you are responsible for verifying this response against
              company policies and regulatory requirements.
            </p>
            <div className="button-group">
              <button
                className="approve-button"
                onClick={() => handleApproval(true)}
                disabled={loading}
              >
                {loading ? '⏳ Processing...' : '✓ Approve Response'}
              </button>
              <button
                className="reject-button"
                onClick={() => handleApproval(false)}
                disabled={loading}
              >
                {loading ? '⏳ Processing...' : '✗ Reject & Request Revision'}
              </button>
            </div>
          </div>

          <div className="approval-checklist">
            <h3>Approval Checklist</h3>
            <div className="checklist-items">
              <label className="checklist-item">
                <input type="checkbox" />
                <span>Answer is accurate and reflects current policy</span>
              </label>
              <label className="checklist-item">
                <input type="checkbox" />
                <span>Citations support the provided answer</span>
              </label>
              <label className="checklist-item">
                <input type="checkbox" />
                <span>Response meets regulatory compliance requirements</span>
              </label>
              <label className="checklist-item">
                <input type="checkbox" />
                <span>No confidential information was inappropriately disclosed</span>
              </label>
            </div>
          </div>
        </>
      )}
    </div>
  )
}

export default ApprovalGate
