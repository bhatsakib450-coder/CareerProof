
import { useState } from 'react'
import ResumeAnalyzer from './ResumeAnalyzer'
import SkillGapAnalyzer from './SkillGapAnalyzer'
import CareerRoadmap from './CareerRoadmap'
import ProjectAnalysis from './ProjectAnalysis'

const flowSteps = [
  { id: 'resume', label: 'Resume Analyzer' },
  { id: 'skill-gap', label: 'Skill Gap Analyzer' },
  { id: 'roadmap', label: 'Career Roadmap' },
  { id: 'project-analysis', label: 'Project Analyzer (Optional)' }
]

function Dashboard({ user, onLogout }) {
  const [activePage, setActivePage] = useState('dashboard')

  // Store the completed skill assessment for the next steps.
  const [assessmentData, setAssessmentData] = useState(null)

  const accessToken = localStorage.getItem('access_token')

  const currentStepIndex = flowSteps.findIndex(
    step => step.id === activePage
  )

  const features = [
    {
      icon: '📄',
      title: 'AI Resume Analyzer',
      description: 'Upload your resume and discover your skills.',
      status: 'Available',
      action: 'resume'
    },
    {
      icon: '🎯',
      title: 'Skill Gap Analyzer',
      description: 'Find missing skills for your dream career.',
      status: 'Available',
      action: 'skill-gap'
    },
    {
      icon: '🚀',
      title: 'Career Roadmap',
      description: 'Get a personalized learning roadmap.',
      status: 'Available',
      action: 'roadmap'
    },
    {
      icon: '💻',
      title: 'Project Analysis',
      description: 'Analyze your GitHub project and discover improvements.',
      status: 'Optional',
      action: 'project-analysis'
    }
  ]

  // Receive assessment data and move to Career Roadmap.
  const handleAssessmentNext = (data) => {
    if (!data || !data.careerId || !data.assessmentId) {
      alert('Assessment information is incomplete. Please try again.')
      return
    }

    setAssessmentData(data)
    setActivePage('roadmap')
  }

  const goToPreviousStep = () => {
    if (currentStepIndex > 0) {
      setActivePage(flowSteps[currentStepIndex - 1].id)
    }
  }

  const goToNextStep = () => {
    // Skill Gap Analyzer must use its own assessment button.
    if (activePage === 'skill-gap') {
      return
    }

    if (currentStepIndex >= 0 && currentStepIndex < flowSteps.length - 1) {
      setActivePage(flowSteps[currentStepIndex + 1].id)
    } else if (activePage === 'project-analysis') {
      setActivePage('dashboard')
    }
  }

  const renderNavigation = () => (
    <div style={{
      background: '#ffffff',
      padding: '18px',
      margin: '20px',
      borderRadius: '12px',
      boxShadow: '0 2px 10px rgba(0,0,0,0.05)'
    }}>
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        gap: '10px',
        flexWrap: 'wrap',
        alignItems: 'center'
      }}>
        <strong style={{ color: '#172554' }}>
          Career Journey
        </strong>

        <span style={{ color: '#64748b', fontSize: '13px' }}>
          Step {currentStepIndex + 1} of 4
        </span>
      </div>

      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(4, minmax(0, 1fr))',
        gap: '7px',
        marginTop: '14px'
      }}>
        {flowSteps.map((step, index) => {
          const isCurrent = index === currentStepIndex
          const isCompletedStep = index < currentStepIndex

          return (
            <button
              key={step.id}
              onClick={() => setActivePage(step.id)}
              title={step.label}
              style={{
                minHeight: '8px',
                padding: '8px 4px',
                border: 'none',
                borderRadius: '20px',
                cursor: 'pointer',
                background: isCurrent || isCompletedStep
                  ? '#2563eb'
                  : '#e2e8f0'
              }}
            />
          )
        })}
      </div>

      <div style={{
        display: 'grid',
        gridTemplateColumns: 'repeat(4, minmax(0, 1fr))',
        gap: '6px',
        marginTop: '8px'
      }}>
        {flowSteps.map((step, index) => (
          <span
            key={step.id}
            style={{
              color: index === currentStepIndex ? '#1d4ed8' : '#64748b',
              fontSize: '11px',
              textAlign: 'center',
              fontWeight: index === currentStepIndex ? 'bold' : 'normal',
              overflowWrap: 'anywhere'
            }}
          >
            {step.label}
          </span>
        ))}
      </div>

      <div style={{
        display: 'flex',
        gap: '10px',
        flexWrap: 'wrap',
        marginTop: '18px'
      }}>
        <button
          onClick={goToPreviousStep}
          disabled={currentStepIndex === 0}
          style={{
            padding: '10px 15px',
            border: '1px solid #cbd5e1',
            borderRadius: '7px',
            background: currentStepIndex === 0 ? '#f1f5f9' : '#ffffff',
            color: currentStepIndex === 0 ? '#94a3b8' : '#334155',
            cursor: currentStepIndex === 0 ? 'not-allowed' : 'pointer'
          }}
        >
          ← Previous Step
        </button>

        <button
          onClick={goToNextStep}
          disabled={activePage === 'skill-gap'}
          style={{
            padding: '10px 15px',
            border: 'none',
            borderRadius: '7px',
            background: activePage === 'skill-gap' ? '#94a3b8' : '#2563eb',
            color: '#ffffff',
            cursor: activePage === 'skill-gap' ? 'not-allowed' : 'pointer'
          }}
        >
          {activePage === 'skill-gap'
            ? 'Complete Assessment Below'
            : activePage === 'roadmap'
              ? 'Optional: Project Analyzer →'
              : activePage === 'project-analysis'
                ? 'Finish → Dashboard'
                : 'Next Step →'}
        </button>

        <button
          onClick={() => setActivePage('dashboard')}
          style={{
            padding: '10px 15px',
            border: '1px solid #cbd5e1',
            borderRadius: '7px',
            background: '#ffffff',
            color: '#334155',
            cursor: 'pointer'
          }}
        >
          Back to Dashboard
        </button>
      </div>

      {activePage === 'roadmap' && (
        <p style={{
          color: '#64748b',
          fontSize: '13px',
          marginBottom: 0
        }}>
          You can skip Project Analyzer and return to your Dashboard whenever you want.
        </p>
      )}
    </div>
  )

  if (activePage === 'resume') {
    return (
      <div>
        {renderNavigation()}
        <ResumeAnalyzer onNext={() => setActivePage('skill-gap')} />
      </div>
    )
  }

  if (activePage === 'skill-gap') {
    return (
      <div>
        {renderNavigation()}
        <SkillGapAnalyzer
          accessToken={accessToken}
          onNext={handleAssessmentNext}
        />
      </div>
    )
  }

  if (activePage === 'roadmap') {
    return (
      <div>
        {renderNavigation()}
        <CareerRoadmap
          onPrevious={() => setActivePage('skill-gap')}
          onNext={() => setActivePage('project-analysis')}
          onDashboard={() => setActivePage('dashboard')}
          initialCareerId={assessmentData?.careerId || null}
          assessmentData={assessmentData}
        />
      </div>
    )
  }

  if (activePage === 'project-analysis') {
    return (
      <div>
        {renderNavigation()}
        <ProjectAnalysis
          onPrevious={() => setActivePage('roadmap')}
          onDashboard={() => setActivePage('dashboard')}
        />
      </div>
    )
  }

  return (
    <div style={{
      minHeight: '100vh',
      background: '#f5f7fb',
      fontFamily: 'Arial, sans-serif',
      padding: '30px'
    }}>
      <header style={{
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center',
        flexWrap: 'wrap',
        gap: '15px'
      }}>
        <h2 style={{ color: '#172554' }}>
          Career<span style={{ color: '#2563eb' }}>Proof</span>
        </h2>

        <button onClick={onLogout} style={{
          padding: '10px 20px',
          background: '#ffffff',
          border: '1px solid #ddd',
          borderRadius: '8px',
          cursor: 'pointer'
        }}>
          Log Out
        </button>
      </header>

      <main style={{ maxWidth: '1100px', margin: '50px auto' }}>
        <h1 style={{ color: '#172554' }}>
          Welcome, {user?.full_name || 'User'}! 👋
        </h1>

        <p style={{ color: '#64748b', fontSize: '16px' }}>
          Your career journey starts here. Let's build your future.
        </p>

        <div style={{
          background: '#ffffff',
          padding: '25px',
          borderRadius: '15px',
          marginTop: '30px',
          boxShadow: '0 3px 15px rgba(0,0,0,0.05)'
        }}>
          <h2 style={{ color: '#172554' }}>Your Career Dashboard</h2>

          <p style={{ color: '#64748b' }}>
            Analyze your skills, improve your resume and prepare for your career.
          </p>
        </div>

        <h2 style={{ color: '#172554', marginTop: '40px' }}>
          Explore Features
        </h2>

        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))',
          gap: '20px',
          marginTop: '20px'
        }}>
          {features.map((feature) => (
            <div
              key={feature.title}
              onClick={() => {
                if (feature.action) {
                  setActivePage(feature.action)
                }
              }}
              style={{
                background: '#ffffff',
                padding: '25px',
                borderRadius: '15px',
                boxShadow: '0 3px 15px rgba(0,0,0,0.05)',
                cursor: 'pointer',
                transition: 'transform 0.2s, box-shadow 0.2s'
              }}
            >
              <div style={{ fontSize: '35px' }}>
                {feature.icon}
              </div>

              <h3 style={{ color: '#172554' }}>
                {feature.title}
              </h3>

              <p style={{ color: '#64748b', lineHeight: '1.6' }}>
                {feature.description}
              </p>

              <small style={{
                color: feature.status === 'Optional' ? '#64748b' : '#16a34a',
                fontWeight: 'bold'
              }}>
                {feature.status}
              </small>
            </div>
          ))}
        </div>
      </main>
    </div>
  )
}

export default Dashboard
