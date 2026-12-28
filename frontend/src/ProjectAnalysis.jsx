
import { useEffect, useState } from 'react'

const API_URL = 'https://https://careerproof-api.onrender.com'

function ProjectAnalysis() {
  const [githubUrl, setGithubUrl] = useState(
    () => localStorage.getItem('project_github_url') || ''
  )

  const [result, setResult] = useState(null)
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(false)
  const [historyLoading, setHistoryLoading] = useState(true)
  const [error, setError] = useState('')

  const getHeaders = () => {
    const token = localStorage.getItem('access_token')

    return {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    }
  }

  // Load previous analysis history
  const loadHistory = async () => {
    setHistoryLoading(true)

    try {
      const response = await fetch(
        `${API_URL}/project-analysis/history`,
        {
          method: 'GET',
          headers: getHeaders()
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Unable to load history.')
      }

      setHistory(data.history || [])
    } catch (err) {
      setError(err.message || 'Unable to load analysis history.')
    } finally {
      setHistoryLoading(false)
    }
  }

  useEffect(() => {
    loadHistory()
  }, [])

  // Analyze GitHub Project
  const analyzeProject = async () => {
    if (!githubUrl.trim()) {
      setError('Please enter a GitHub repository URL.')
      return
    }

    const token = localStorage.getItem('access_token')

    if (!token) {
      setError('Your login session has expired. Please login again.')
      return
    }

    localStorage.setItem('project_github_url', githubUrl.trim())

    setLoading(true)
    setError('')
    setResult(null)

    try {
      const response = await fetch(
        `${API_URL}/project-analysis/analyze`,
        {
          method: 'POST',
          headers: getHeaders(),
          body: JSON.stringify({
            github_url: githubUrl.trim()
          })
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Project analysis failed.')
      }

      setResult(data)

      // Refresh history after successful analysis
      await loadHistory()

    } catch (err) {
      setError(err.message || 'Unable to connect to the backend.')
    } finally {
      setLoading(false)
    }
  }

  // Open a previous analysis
  const openHistoryItem = (item) => {
    setResult({
      message: 'Previous project analysis',
      project: {
        name: item.project_name,
        description: item.description,
        owner: item.owner,
        github_url: item.github_url,
        visibility: item.visibility,
        stars: item.stars,
        forks: item.forks,
        default_branch: item.default_branch
      },
      languages: item.languages || {},
      total_files: item.total_files,
      root_files: item.root_files || [],
      readme_preview: item.readme_preview,
      improvement_suggestions: item.improvement_suggestions || []
    })

    setGithubUrl(item.github_url || '')
  }

  return (
    <div style={{
      maxWidth: '1000px',
      margin: '30px auto',
      padding: '25px',
      color: '#1f2937'
    }}>
      <h1>GitHub Project Analysis</h1>

      <p>
        Analyze your GitHub repository and get project
        information and improvement suggestions.
      </p>

      <div style={{
        background: '#ffffff',
        padding: '25px',
        borderRadius: '12px',
        boxShadow: '0 2px 10px rgba(0,0,0,0.08)'
      }}>
        <label>
          <strong>GitHub Repository URL</strong>
        </label>

        <input
          type="url"
          value={githubUrl}
          onChange={(e) => {
            setGithubUrl(e.target.value)
            localStorage.setItem('project_github_url', e.target.value)
          }}
          placeholder="https://github.com/username/repository"
          style={{
            width: '100%',
            padding: '13px',
            marginTop: '10px',
            marginBottom: '15px',
            border: '1px solid #d1d5db',
            borderRadius: '7px',
            boxSizing: 'border-box'
          }}
        />

        <button
          onClick={analyzeProject}
          disabled={loading}
          style={{
            padding: '12px 22px',
            background: '#2563eb',
            color: 'white',
            border: 'none',
            borderRadius: '7px',
            cursor: 'pointer'
          }}
        >
          {loading ? 'Analyzing...' : 'Analyze Project'}
        </button>

        {error && (
          <p style={{ color: 'red', marginTop: '15px' }}>
            {error}
          </p>
        )}
      </div>

      {/* Analysis History */}
      <div style={{
        marginTop: '25px',
        background: '#ffffff',
        padding: '25px',
        borderRadius: '12px',
        boxShadow: '0 2px 10px rgba(0,0,0,0.08)'
      }}>
        <h2>Project Analysis History</h2>

        {historyLoading ? (
          <p>Loading history...</p>
        ) : history.length > 0 ? (
          <ul>
            {history.map((item) => (
              <li key={item.id} style={{ marginBottom: '12px' }}>
                <button
                  onClick={() => openHistoryItem(item)}
                  style={{
                    padding: '9px 14px',
                    border: '1px solid #d1d5db',
                    borderRadius: '6px',
                    background: '#f9fafb',
                    cursor: 'pointer',
                    textAlign: 'left'
                  }}
                >
                  {item.project_name} — {item.github_url}
                </button>
              </li>
            ))}
          </ul>
        ) : (
          <p>No previous project analyses found.</p>
        )}
      </div>

      {/* Analysis Result */}
      {result && (
        <div style={{
          marginTop: '25px',
          background: '#ffffff',
          padding: '25px',
          borderRadius: '12px',
          boxShadow: '0 2px 10px rgba(0,0,0,0.08)'
        }}>
          <h2>{result.message}</h2>

          <h3>Project Details</h3>

          <p><strong>Name:</strong> {result.project?.name || 'Not available'}</p>
          <p><strong>Description:</strong> {result.project?.description || 'Not provided'}</p>
          <p><strong>Owner:</strong> {result.project?.owner || 'Not available'}</p>
          <p><strong>Visibility:</strong> {result.project?.visibility || 'Not available'}</p>
          <p><strong>Stars:</strong> {result.project?.stars ?? 0}</p>
          <p><strong>Forks:</strong> {result.project?.forks ?? 0}</p>

          <p>
            <strong>GitHub:</strong>{' '}
            <a
              href={result.project?.github_url}
              target="_blank"
              rel="noreferrer"
            >
              Open Repository
            </a>
          </p>

          <h3>Programming Languages</h3>

          {Object.keys(result.languages || {}).length > 0 ? (
            <ul>
              {Object.entries(result.languages).map(([language, bytes]) => (
                <li key={language}>
                  {language}: {bytes} bytes
                </li>
              ))}
            </ul>
          ) : (
            <p>No language information available.</p>
          )}

          <h3>Repository Files</h3>
          <p>Total items: {result.total_files}</p>

          <ul>
            {(result.root_files || []).map((file, index) => (
              <li key={index}>{file}</li>
            ))}
          </ul>

          <h3>README Preview</h3>

          <pre style={{
            whiteSpace: 'pre-wrap',
            overflowWrap: 'anywhere',
            background: '#f3f4f6',
            padding: '15px',
            borderRadius: '7px'
          }}>
            {result.readme_preview || 'README is not available.'}
          </pre>

          <h3>Improvement Suggestions</h3>

          <ul>
            {(result.improvement_suggestions || []).map((suggestion, index) => (
              <li key={index}>{suggestion}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

export default ProjectAnalysis
