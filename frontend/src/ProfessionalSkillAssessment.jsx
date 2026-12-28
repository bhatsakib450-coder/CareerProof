
import { useEffect, useState } from 'react'

const API_URL = 'https://https://careerproof-api.onrender.com'

const ratingOptions = ['Advanced', 'Intermediate', 'Basic', 'Not Studied']

const levelValues = {
  'Not Studied': 0,
  Basic: 1,
  Intermediate: 2,
  Advanced: 3
}

const priorityValues = {
  High: 1,
  Medium: 2,
  Low: 3
}

const styles = {
  page: {
    maxWidth: '950px',
    margin: '25px auto',
    padding: '20px',
    color: '#e8eef7',
    fontFamily: 'Inter, Segoe UI, Arial, sans-serif'
  },
  card: {
    background: 'linear-gradient(145deg, #1d2d45, #17263b)',
    border: '1px solid #344963',
    borderRadius: '16px',
    padding: '26px',
    marginBottom: '22px',
    boxShadow: '0 8px 24px rgba(0,0,0,0.16)'
  },
  priorityCard: {
    background: 'linear-gradient(145deg, #dce7f2, #cbd9e8)',
    border: '1px solid #aebfd1',
    borderRadius: '16px',
    padding: '26px',
    marginBottom: '22px',
    color: '#17263b',
    boxShadow: '0 8px 24px rgba(0,0,0,0.12)'
  },
  heading: {
    color: '#f1f5f9',
    marginTop: '0'
  },
  button: {
    padding: '12px 20px',
    border: '1px solid #3b82a0',
    borderRadius: '9px',
    background: 'linear-gradient(135deg, #167c91, #0f647d)',
    color: '#ffffff',
    cursor: 'pointer',
    fontSize: '15px',
    fontWeight: '600',
    margin: '6px',
    transition: 'all 0.2s ease'
  },
  primaryButton: {
    padding: '13px 22px',
    border: 'none',
    borderRadius: '9px',
    background: 'linear-gradient(135deg, #14b8a6, #0d9488)',
    color: '#ffffff',
    cursor: 'pointer',
    fontSize: '15px',
    fontWeight: '700',
    margin: '6px',
    boxShadow: '0 4px 14px rgba(13,148,136,0.2)'
  },
  input: {
    width: '100%',
    padding: '12px',
    marginTop: '8px',
    marginBottom: '15px',
    borderRadius: '9px',
    border: '1px solid #506780',
    background: '#17263b',
    color: '#f8fafc',
    fontSize: '15px',
    boxSizing: 'border-box'
  },
  skillCard: {
    padding: '19px',
    marginTop: '15px',
    background: '#263950',
    border: '1px solid #405771',
    borderRadius: '12px',
    color: '#e8eef7'
  },
  mutedText: {
    color: '#c2cfde',
    lineHeight: '1.7'
  },
  successBox: {
    marginTop: '20px',
    padding: '17px',
    background: 'linear-gradient(135deg, #104e4a, #123d43)',
    border: '1px solid #247d78',
    borderRadius: '11px',
    color: '#e6fffb'
  },
  recommendationBox: {
    marginTop: '15px',
    padding: '15px',
    background: '#192b40',
    border: '1px solid #354c64',
    borderRadius: '10px'
  },
  divider: {
    borderColor: '#40546b',
    margin: '22px 0'
  }
}

function getPriority(readiness) {
  if (readiness < 50) return 'High'
  if (readiness < 100) return 'Medium'
  return 'Low'
}

function getRecommendation(skill) {
  const topics = skill.topics || []

  if (skill.status === 'Meets Requirement') {
    return `Your current self-reported level meets the required level. Practise ${skill.skill_name} through practical exercises and projects to maintain your knowledge.`
  }

  if (topics.length === 0) {
    return `Start learning the fundamentals of ${skill.skill_name} and practise with small projects.`
  }

  return `Improve ${skill.skill_name} by studying these topics: ${topics.join(', ')}. Start with the basics and gradually practise them through small projects.`
}

function ProfessionalSkillAssessment({ careerGoal, onBack, onNext }) {
  const [career, setCareer] = useState(null)
  const [ratings, setRatings] = useState({})
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [saveError, setSaveError] = useState('')
  const [saving, setSaving] = useState(false)
  const [submitted, setSubmitted] = useState(false)
  const [savedAssessmentId, setSavedAssessmentId] = useState(null)

  const [showHistory, setShowHistory] = useState(false)
  const [history, setHistory] = useState([])
  const [historyLoading, setHistoryLoading] = useState(false)
  const [historyError, setHistoryError] = useState('')
  const [selectedHistoryReport, setSelectedHistoryReport] = useState(null)
  const [reportLoading, setReportLoading] = useState(false)
  const [reportError, setReportError] = useState('')

  useEffect(() => {
    let cancelled = false

    async function loadCareerSkills() {
      try {
        setLoading(true)
        setError('')

        const response = await fetch(`${API_URL}/professional-careers/`)

        if (!response.ok) {
          throw new Error('Could not load professional careers.')
        }

        const data = await response.json()
        const selectedCareer = data.careers.find(
          item => item.career_name === careerGoal
        )

        if (!selectedCareer) {
          throw new Error('This career is not available in the database yet.')
        }

        const detailResponse = await fetch(
          `${API_URL}/professional-careers/${selectedCareer.id}`
        )

        if (!detailResponse.ok) {
          throw new Error('Could not load career requirements.')
        }

        const detailData = await detailResponse.json()

        if (!cancelled) {
          setCareer(detailData)
        }
      } catch (err) {
        if (!cancelled) setError(err.message)
      } finally {
        if (!cancelled) setLoading(false)
      }
    }

    loadCareerSkills()

    return () => {
      cancelled = true
    }
  }, [careerGoal])

  const updateRating = (skillName, value) => {
    setRatings(previous => ({
      ...previous,
      [skillName]: value
    }))
  }

  const analysis = career?.skills?.map(skill => {
    const required = levelValues[skill.required_level] || 1
    const current = levelValues[ratings[skill.skill_name]] || 0

    const readiness = Math.min(100, Math.round((current / required) * 100))

    let status = 'Meets Requirement'
    if (current === 0) status = 'Not Studied'
    else if (current < required) status = 'Skill Gap'

    const result = {
      ...skill,
      currentLevel: ratings[skill.skill_name],
      readiness,
      status,
      priority: getPriority(readiness)
    }

    return {
      ...result,
      recommendation: getRecommendation(result)
    }
  }) || []

  const totalRequiredLevel = analysis.reduce(
    (total, item) => total + (levelValues[item.required_level] ?? 1),
    0
  )

  const totalCurrentLevel = analysis.reduce(
    (total, item) => total + (levelValues[item.currentLevel] ?? 0),
    0
  )

  const overallReadiness = totalRequiredLevel
    ? Math.min(100, Math.round((totalCurrentLevel / totalRequiredLevel) * 100))
    : 0

  const sortedAnalysis = [...analysis].sort(
    (a, b) =>
      priorityValues[a.priority] - priorityValues[b.priority] ||
      a.readiness - b.readiness
  )

  const highPriority = analysis.filter(item => item.priority === 'High').length
  const mediumPriority = analysis.filter(item => item.priority === 'Medium').length
  const lowPriority = analysis.filter(item => item.priority === 'Low').length
  const gaps = analysis.filter(item => item.status !== 'Meets Requirement')

  // Send the completed assessment to the Career Roadmap.
  const handleNextToRoadmap = () => {
    if (!career || !savedAssessmentId || !onNext) return

    const assessmentData = {
      careerId: career.id,
      careerName: career.career_name,
      assessmentId: savedAssessmentId,
      overallReadiness,
      totalSkills: analysis.length,
      skillGaps: gaps.length,
      skillResults: analysis.map(item => ({
        skill_name: item.skill_name,
        required_level: item.required_level,
        current_level: item.currentLevel,
        readiness: item.readiness,
        status: item.status,
        priority: item.priority,
        topics: item.topics || [],
        recommendation: item.recommendation
      })),
      highPriority,
      mediumPriority,
      lowPriority
    }

    onNext(assessmentData)
  }

  const handleSubmit = async () => {
    if (!career?.skills?.length) return

    const incomplete = career.skills.some(skill => !ratings[skill.skill_name])
    if (incomplete) {
      alert('Please rate all required skills.')
      return
    }

    const accessToken = localStorage.getItem('access_token')
    if (!accessToken) {
      setSaveError('Your login session is missing. Please log in again.')
      return
    }

    setSaving(true)
    setSaveError('')

    try {
      const payload = {
        career_id: career.id,
        overall_readiness: overallReadiness,
        total_skills: analysis.length,
        skill_gaps: gaps.length,
        skill_results: analysis.map(item => ({
          skill_name: item.skill_name,
          required_level: item.required_level,
          current_level: item.currentLevel,
          readiness: item.readiness,
          status: item.status,
          priority: item.priority,
          topics: item.topics || [],
          recommendation: item.recommendation
        })),
        assessment_type: 'self_assessment'
      }

      const response = await fetch(`${API_URL}/professional-assessments/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${accessToken}`
        },
        body: JSON.stringify(payload)
      })

      const data = await response.json()

      if (!response.ok) {
        if (response.status === 401) {
          throw new Error(
            'Your login session has expired. Please log out and log in again.'
          )
        }
        throw new Error(data.detail || 'Could not save your assessment.')
      }

      setSavedAssessmentId(data.assessment_id)
      setSubmitted(true)
    } catch (err) {
      setSaveError(err.message)
    } finally {
      setSaving(false)
    }
  }

  const loadAssessmentHistory = async () => {
    const accessToken = localStorage.getItem('access_token')

    if (!accessToken) {
      setHistoryError('Please log in again to view your history.')
      return
    }

    setHistoryLoading(true)
    setHistoryError('')
    setReportError('')
    setSelectedHistoryReport(null)

    try {
      const response = await fetch(
        `${API_URL}/professional-assessments/my-history`,
        {
          headers: { Authorization: `Bearer ${accessToken}` }
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Could not load assessment history.')
      }

      setHistory(data.history || [])
      setShowHistory(true)
    } catch (err) {
      setHistoryError(err.message)
    } finally {
      setHistoryLoading(false)
    }
  }

  const viewHistoryReport = async assessmentId => {
    const accessToken = localStorage.getItem('access_token')

    if (!accessToken) {
      setReportError('Please log in again to view this report.')
      return
    }

    if (!assessmentId) {
      setReportError('Assessment ID is missing for this history record.')
      return
    }

    setReportLoading(true)
    setReportError('')
    setSelectedHistoryReport(null)

    try {
      const response = await fetch(
        `${API_URL}/professional-assessments/${assessmentId}`,
        {
          headers: { Authorization: `Bearer ${accessToken}` }
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Could not load this report.')
      }

      setSelectedHistoryReport(data)
    } catch (err) {
      setReportError(err.message)
    } finally {
      setReportLoading(false)
    }
  }

  if (loading) {
    return (
      <div style={styles.page}>
        <div style={styles.card}>
          <h2 style={styles.heading}>Loading Career Requirements...</h2>
          <p style={styles.mutedText}>Connecting to CareerProof Database.</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div style={styles.page}>
        <div style={styles.card}>
          <h2 style={{ color: '#fca5a5' }}>Unable to Load Career Skills</h2>
          <p style={styles.mutedText}>{error}</p>
          <button style={styles.button} onClick={onBack}>Go Back</button>
        </div>
      </div>
    )
  }

  return (
    <div style={styles.page}>
      <div style={{ marginBottom: '28px' }}>
        <h1 style={{ color: '#8bc5ff', fontSize: '30px' }}>
          Professional Skill Gap Analyzer
        </h1>
        <p style={{ color: '#e2eaf4', fontSize: '17px', fontWeight: '600' }}>
          Career Goal: {career.career_name}
        </p>
        <p style={styles.mutedText}>{career.description}</p>
      </div>

      {!submitted ? (
        <div style={styles.card}>
          <h2 style={styles.heading}>Rate Your Current Skills</h2>
          <p style={styles.mutedText}>
            Compare your current knowledge with the required career level.
            Choose your level honestly for every skill.
          </p>

          {career.skills.map(skill => (
            <div key={skill.id} style={styles.skillCard}>
              <h3 style={styles.heading}>{skill.skill_name}</h3>
              <p>
                Required Level: <strong>{skill.required_level}</strong>
              </p>
              <p style={styles.mutedText}>
                Topics: {skill.topics?.join(', ')}
              </p>

              <label style={{ color: '#f1f5f9', fontWeight: '600' }}>
                Your Current Level
              </label>
              <select
                style={styles.input}
                value={ratings[skill.skill_name] || ''}
                onChange={event =>
                  updateRating(skill.skill_name, event.target.value)
                }
              >
                <option value="">Select your level</option>
                {ratingOptions.map(option => (
                  <option key={option} value={option}>{option}</option>
                ))}
              </select>
            </div>
          ))}

          {saveError && (
            <p style={{ color: '#fca5a5', marginTop: '15px' }}>
              {saveError}
            </p>
          )}

          <button style={styles.button} onClick={onBack} disabled={saving}>
            Back
          </button>
          <button
            style={{ ...styles.primaryButton, opacity: saving ? 0.7 : 1 }}
            onClick={handleSubmit}
            disabled={saving}
          >
            {saving ? 'Saving Assessment...' : 'Analyze My Skill Gaps'}
          </button>
        </div>
      ) : (
        <>
          <div style={styles.card}>
            <h2 style={styles.heading}>Your Skill Gap Analysis</h2>

            <p style={styles.mutedText}>
              Career: {career.career_name}
            </p>

            <h1 style={{
              color: '#83c5ff',
              fontSize: '48px',
              margin: '12px 0'
            }}>
              {overallReadiness}%
            </h1>

            <p style={{ color: '#f1f5f9', fontWeight: '600' }}>
              Self-Reported Career Readiness
            </p>

            <p style={styles.mutedText}>
              This is an initial estimate based on your selected skill levels,
              not a verified practical test score.
            </p>

            <div style={styles.successBox}>
              <p style={{
                color: '#75f0d6',
                fontWeight: '700',
                fontSize: '16px',
                marginTop: '0'
              }}>
                Assessment saved successfully!
              </p>

              <p>Assessment ID: {savedAssessmentId}</p>
              <p>Your result is now stored in your CareerProof account.</p>

              {onNext && (
                <button
                  style={styles.primaryButton}
                  onClick={handleNextToRoadmap}
                >
                  Next Step: Career Roadmap →
                </button>
              )}
            </div>
          </div>

          <div style={styles.priorityCard}>
            <h2 style={{
              color: '#17263b',
              marginTop: '0'
            }}>
              Skill Priority Overview
            </h2>

            <p>
              <strong style={{ color: '#b42332' }}>High Priority:</strong>
              {' '}{highPriority} skills
            </p>

            <p>
              <strong style={{ color: '#9a6500' }}>Medium Priority:</strong>
              {' '}{mediumPriority} skills
            </p>

            <p>
              <strong style={{ color: '#147348' }}>Low Priority:</strong>
              {' '}{lowPriority} skills
            </p>

            <p style={{
              color: '#34465a',
              lineHeight: '1.7'
            }}>
              Improve High Priority skills first, followed by Medium Priority
              skills.
            </p>
          </div>

          <div style={styles.card}>
            <h2 style={styles.heading}>Personalized Skill Improvement Plan</h2>

            {sortedAnalysis.map(item => (
              <div key={item.id} style={styles.skillCard}>
                <h3 style={styles.heading}>{item.skill_name}</h3>
                <p>Required Level: {item.required_level}</p>
                <p>Your Level: {item.currentLevel}</p>
                <p>
                  Skill Readiness: <strong>{item.readiness}%</strong>
                </p>

                <div style={{
                  height: '9px',
                  background: '#40546b',
                  borderRadius: '10px',
                  overflow: 'hidden'
                }}>
                  <div style={{
                    width: `${item.readiness}%`,
                    height: '100%',
                    background: 'linear-gradient(90deg, #14b8a6, #60c8e8)'
                  }} />
                </div>

                <p>Status: <strong>{item.status}</strong></p>

                <p>
                  Priority:{' '}
                  <strong style={{
                    color: item.priority === 'High'
                      ? '#ff9696'
                      : item.priority === 'Medium'
                        ? '#ffd166'
                        : '#75e0a5'
                  }}>
                    {item.priority}
                  </strong>
                </p>

                <div style={styles.recommendationBox}>
                  <strong style={{ color: '#8ed8ff' }}>
                    Recommended Learning Plan
                  </strong>
                  <p style={styles.mutedText}>{item.recommendation}</p>
                </div>
              </div>
            ))}

            <h3 style={styles.heading}>
              Skills Requiring Improvement: {gaps.length}
            </h3>

            <button
              style={styles.button}
              onClick={() => {
                setSubmitted(false)
                setSavedAssessmentId(null)
                setSaveError('')
              }}
            >
              Edit My Assessment
            </button>

            <button style={styles.button} onClick={onBack}>
              Back to Career Selection
            </button>

            <button
              style={styles.primaryButton}
              onClick={loadAssessmentHistory}
              disabled={historyLoading}
            >
              {historyLoading ? 'Loading History...' : 'View Assessment History'}
            </button>

            {historyError && (
              <p style={{ color: '#fca5a5', marginTop: '15px' }}>
                {historyError}
              </p>
            )}
          </div>

          {showHistory && (
            <div style={styles.card}>
              <h2 style={styles.heading}>My Assessment History</h2>

              <p style={styles.mutedText}>
                Your previously saved career assessments.
              </p>

              {reportLoading && (
                <p style={{ color: '#8bc5ff' }}>
                  Loading saved assessment report...
                </p>
              )}

              {reportError && (
                <p style={{ color: '#fca5a5' }}>{reportError}</p>
              )}

              {selectedHistoryReport && (
                <div style={styles.skillCard}>
                  <h2 style={{ color: '#8bc5ff' }}>
                    Saved Assessment Report
                  </h2>

                  <h3 style={styles.heading}>
                    {selectedHistoryReport.career || 'Professional Career'}
                  </h3>

                  <p>Assessment ID: {selectedHistoryReport.assessment_id}</p>

                  <h1 style={{ color: '#83c5ff', fontSize: '42px' }}>
                    {selectedHistoryReport.overall_readiness}%
                  </h1>

                  <p>Overall Career Readiness</p>
                  <p>Total Skills: {selectedHistoryReport.total_skills}</p>

                  <p>
                    Skills Requiring Improvement: {selectedHistoryReport.skill_gaps}
                  </p>

                  <p>
                    Assessment Date: {selectedHistoryReport.created_at
                      ? new Date(selectedHistoryReport.created_at).toLocaleString()
                      : 'Date unavailable'}
                  </p>

                  <hr style={styles.divider} />

                  <h3 style={styles.heading}>Detailed Skill Analysis</h3>

                  {(selectedHistoryReport.skill_results || []).map(
                    (skill, index) => (
                      <div key={index} style={styles.skillCard}>
                        <h3 style={styles.heading}>{skill.skill_name}</h3>

                        <p>
                          Required Level: {skill.required_level || 'Not available'}
                        </p>
                        <p>
                          Your Level: {skill.current_level || 'Not selected'}
                        </p>
                        <p>Skill Readiness: {skill.readiness ?? 0}%</p>

                        <p>
                          Status: <strong>{skill.status || 'Not available'}</strong>
                        </p>

                        <p>
                          Priority: <strong>{skill.priority || 'Not available'}</strong>
                        </p>

                        <p>
                          Topics: {(skill.topics || []).join(', ') || 'No topics available'}
                        </p>

                        <div style={styles.recommendationBox}>
                          <strong style={{ color: '#8ed8ff' }}>
                            Recommended Learning Plan
                          </strong>
                          <p style={styles.mutedText}>
                            {skill.recommendation || 'No recommendation available.'}
                          </p>
                        </div>
                      </div>
                    )
                  )}

                  <button
                    style={styles.button}
                    onClick={() => {
                      setSelectedHistoryReport(null)
                      setReportError('')
                    }}
                  >
                    Back to History
                  </button>
                </div>
              )}

              <h3 style={styles.heading}>Previous Assignments</h3>

              {history.length === 0 ? (
                <p>No assessment history found.</p>
              ) : (
                history.map((item, index) => {
                  const assessmentId = item.assessment_id || item.id

                  return (
                    <div
                      key={assessmentId || index}
                      style={styles.skillCard}
                    >
                      <h3 style={styles.heading}>
                        {item.career || item.career_name || 'Professional Career'}
                      </h3>

                      <p>Assessment ID: {assessmentId}</p>

                      <h2 style={{ color: '#83c5ff' }}>
                        {item.overall_readiness}%
                      </h2>

                      <p>Overall Readiness</p>

                      <p>
                        Date: {item.created_at
                          ? new Date(item.created_at).toLocaleString()
                          : 'Date unavailable'}
                      </p>

                      <button
                        style={styles.button}
                        onClick={() => viewHistoryReport(assessmentId)}
                        disabled={reportLoading || !assessmentId}
                      >
                        {reportLoading ? 'Loading Report...' : 'View Report'}
                      </button>
                    </div>
                  )
                })
              )}

              <button
                style={styles.button}
                onClick={() => {
                  setShowHistory(false)
                  setSelectedHistoryReport(null)
                  setReportError('')
                }}
              >
                Hide History
              </button>
            </div>
          )}
        </>
      )}
    </div>
  )
}

export default ProfessionalSkillAssessment
