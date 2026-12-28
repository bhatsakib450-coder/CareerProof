
import { useEffect, useState } from 'react'

const API_URL = 'https://https://careerproof-api.onrender.com'

function ResumeAnalyzer({ onNext }) {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [historyLoading, setHistoryLoading] = useState(true)
  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])
  const [error, setError] = useState('')

  const token = localStorage.getItem('access_token')

  async function loadHistory() {
    if (!token) {
      setError('Please login again to view your resume history.')
      setHistoryLoading(false)
      return
    }

    setHistoryLoading(true)

    try {
      const response = await fetch(
        `${API_URL}/resume-analysis/history`,
        {
          method: 'GET',
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Unable to load resume history.')
      }

      const records = data.history || []

      setHistory(records)

      if (records.length > 0) {
        setResult(previous => previous || {
          ...records[0],
          message: 'Previously saved resume analysis.'
        })
      }

    } catch (err) {
      setError(err.message)
    } finally {
      setHistoryLoading(false)
    }
  }

  useEffect(() => {
    loadHistory()
  }, [])

  function handleFileChange(event) {
    const selectedFile = event.target.files?.[0] || null

    setFile(selectedFile)
    setError('')
  }

  async function handleAnalyze() {
    if (!file) {
      setError('Please select a PDF resume first.')
      return
    }

    if (!token) {
      setError('Login session expired. Please login again.')
      return
    }

    const formData = new FormData()
    formData.append('file', file)

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch(
        `${API_URL}/analyze-resume`,
        {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${token}`
          },
          body: formData
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Resume analysis failed.')
      }

      setResult(data)
      setFile(null)

      await loadHistory()

    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  function openHistoryItem(item) {
    setResult({
      ...item,
      message: 'Previously saved resume analysis.'
    })

    setError('')
  }

  const ai = result?.ai_analysis || {}

  function showList(items) {
    if (!Array.isArray(items) || items.length === 0) {
      return <p>Not available.</p>
    }

    return (
      <ul>
        {items.map((item, index) => (
          <li key={index}>
            {typeof item === 'string'
              ? item
              : JSON.stringify(item)}
          </li>
        ))}
      </ul>
    )
  }

  const sectionStyle = {
    background: 'white',
    padding: '22px',
    borderRadius: '12px',
    marginTop: '18px',
    boxShadow: '0 2px 10px rgba(0,0,0,0.04)'
  }

  const buttonStyle = {
    padding: '10px 16px',
    background: '#2563eb',
    color: 'white',
    border: 'none',
    borderRadius: '7px',
    cursor: 'pointer'
  }

  return (
    <div style={{
      minHeight: '100vh',
      background: '#f5f7fb',
      padding: '30px 15px',
      fontFamily: 'Arial, sans-serif'
    }}>
      <div style={{ maxWidth: '850px', margin: 'auto' }}>

        <h1 style={{ color: '#172554' }}>
          AI Resume Analyzer
        </h1>

        <p style={{ color: '#64748b' }}>
          Discover your professional strengths and career opportunities.
        </p>

        {/* Upload Resume */}

        <div style={{
          ...sectionStyle,
          textAlign: 'center',
          padding: '35px 15px'
        }}>
          <div style={{ fontSize: '45px' }}>📄</div>

          <h2>Upload Your Resume</h2>

          <p>Select your resume in PDF format.</p>

          <input
            type="file"
            accept=".pdf,application/pdf"
            onChange={handleFileChange}
          />

          {file && (
            <p style={{ color: '#2563eb' }}>
              Selected: {file.name}
            </p>
          )}

          <br />

          <button
            onClick={handleAnalyze}
            disabled={!file || loading}
            style={{
              ...buttonStyle,
              marginTop: '20px',
              background: file && !loading ? '#2563eb' : '#94a3b8'
            }}
          >
            {loading ? 'Analyzing Resume...' : 'Analyze Resume'}
          </button>

          {error && (
            <p style={{ color: '#dc2626', marginTop: '20px' }}>
              {error}
            </p>
          )}
        </div>

        {/* Resume Analysis History */}

        <div style={sectionStyle}>
          <h2>📂 Previous Resume Reports</h2>

          {historyLoading ? (
            <p>Loading your previous reports...</p>
          ) : history.length === 0 ? (
            <p>No previous resume reports found. Upload your first resume.</p>
          ) : (
            <div>
              {history.map((item) => (
                <div
                  key={item.id}
                  style={{
                    border: '1px solid #e2e8f0',
                    padding: '14px',
                    borderRadius: '8px',
                    marginTop: '12px',
                    display: 'flex',
                    justifyContent: 'space-between',
                    alignItems: 'center',
                    gap: '12px',
                    flexWrap: 'wrap'
                  }}
                >
                  <div>
                    <strong>{item.filename}</strong>

                    <p style={{
                      color: '#64748b',
                      fontSize: '13px',
                      margin: '6px 0 0'
                    }}>
                      {item.created_at
                        ? new Date(item.created_at).toLocaleString()
                        : 'Saved report'}
                    </p>
                  </div>

                  <button
                    onClick={() => openHistoryItem(item)}
                    style={buttonStyle}
                  >
                    View Report
                  </button>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Analysis Result */}

        {result && (
          <>
            <div style={sectionStyle}>
              <h2>AI Analysis Report</h2>

              <p>{result.message}</p>

              <p style={{ color: '#64748b' }}>
                Resume: {result.filename}
              </p>

              <h3>Resume Score</h3>

              <h1 style={{ color: '#2563eb', fontSize: '42px' }}>
                {ai.resume_score ?? 'N/A'}
                {ai.resume_score !== undefined ? '/100' : ''}
              </h1>

              <h3>Career Field</h3>
              <p>{ai.career_field || 'Not identified'}</p>
            </div>

            <div style={sectionStyle}>
              <h3>💪 Your Strengths</h3>
              {showList(ai.strengths)}
            </div>

            <div style={sectionStyle}>
              <h3>⚠️ Areas to Improve</h3>
              {showList(ai.weaknesses)}
            </div>

            <div style={sectionStyle}>
              <h3>📚 Missing Skills</h3>
              {showList(ai.missing_skills)}
            </div>

            <div style={sectionStyle}>
              <h3>🎯 Suitable Career Roles</h3>
              {showList(ai.suitable_career_roles)}
            </div>

            <div style={sectionStyle}>
              <h3>🚀 Personalized Learning Roadmap</h3>
              {showList(ai.improvement_roadmap)}
            </div>

            {/* Next Step Navigation */}

            <div style={{
              ...sectionStyle,
              display: 'flex',
              justifyContent: 'flex-end'
            }}>
              <button
                onClick={onNext}
                disabled={!onNext}
                style={{
                  ...buttonStyle,
                  opacity: onNext ? 1 : 0.5
                }}
              >
                Next Step: Skill Gap Analyzer →
              </button>
            </div>
          </>
        )}

      </div>
    </div>
  )
}

export default ResumeAnalyzer
