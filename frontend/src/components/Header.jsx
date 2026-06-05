import React from 'react'
import '../styles/Header.css'

function Header() {
  return (
    <header className="header">
      <div className="header-content">
        <div className="logo-section">
          <h1>🏦 Compliance Knowledge Agent</h1>
          <p>Banking & Financial Services Policy Query System</p>
        </div>
        <div className="header-status">
          <div className="status-badge">
            <span className="status-dot active"></span>
            Connected to Backend
          </div>
        </div>
      </div>
    </header>
  )
}

export default Header
