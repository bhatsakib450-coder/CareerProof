
import { useState } from 'react'
import './App.css'
import Auth from './Auth'
import Dashboard from './Dashboard'

function App() {
  const [showAuth, setShowAuth] = useState(false)

  const [user, setUser] = useState(() => {
    const savedUser = localStorage.getItem('user')
    return savedUser ? JSON.parse(savedUser) : null
  })

  function handleLogin(userData) {
    localStorage.setItem('user', JSON.stringify(userData))
    setUser(userData)
  }

  function handleLogout() {
    localStorage.removeItem('user')
    localStorage.removeItem('access_token')
    setUser(null)
    setShowAuth(false)
  }

  if (user) {
    return <Dashboard user={user} onLogout={handleLogout} />
  }

  if (showAuth) {
    return <Auth onLogin={handleLogin} />
  }

  return (
    <div className="app">
      <nav className="navbar">
        <div className="logo">Career<span>Proof</span></div>
        <div className="nav-links">
          <a href="#features">Features</a>
          <a href="#how-it-works">How It Works</a>
          <a href="#about">About</a>
        </div>
        <button className="login-btn" onClick={() => setShowAuth(true)}>
          Log In
        </button>
      </nav>

      <main className="hero">
        <div className="hero-content">
          <div className="tag">AI-POWERED CAREER INTELLIGENCE</div>
          <h1>
            Turn Your Skills Into
            <span> Career Opportunities.</span>
          </h1>
          <p>
            Discover your strengths, analyze your resume, identify skill gaps
            and build a smarter career roadmap with CareerProof.
          </p>
          <div className="hero-buttons">
            <button className="primary-btn" onClick={() => setShowAuth(true)}>
              Get Started →
            </button>
            <button className="secondary-btn" onClick={() => document.getElementById('features').scrollIntoView()}>
              Explore Features
            </button>
          </div>
          <div className="trust-text">
            Intelligent Career Guidance • Practical Skill Assessment
          </div>
        </div>

        <div className="hero-card">
          <div className="card-top">
            <span>Career Intelligence</span>
            <span className="live-dot">● Live Preview</span>
          </div>
          <div className="score-circle">
            <div>
              <strong>85%</strong>
              <small>Career Readiness</small>
            </div>
          </div>
          <div className="skill">
            <div><span>Python</span><b>90%</b></div>
            <div className="progress"><i style={{ width: '90%' }}></i></div>
          </div>
          <div className="skill">
            <div><span>React</span><b>75%</b></div>
            <div className="progress"><i style={{ width: '75%' }}></i></div>
          </div>
          <div className="skill">
            <div><span>Machine Learning</span><b>65%</b></div>
            <div className="progress"><i style={{ width: '65%' }}></i></div>
          </div>
          <div className="recommendation">
            <span>✦ AI Recommendation</span>
            <p>Improve your Machine Learning skills to unlock new opportunities.</p>
          </div>
        </div>
      </main>

      <section className="features" id="features">
        <div className="section-heading">
          <span>WHAT CAREERPROOF OFFERS</span>
          <h2>Build Your Career With Intelligence</h2>
        </div>
        <div className="feature-grid">
          <div className="feature-box">
            <div className="feature-icon">📄</div>
            <h3>AI Resume Analysis</h3>
            <p>Analyze your resume and discover your professional strengths.</p>
          </div>
          <div className="feature-box">
            <div className="feature-icon">🎯</div>
            <h3>Skill Gap Analysis</h3>
            <p>Identify missing skills and understand what to improve.</p>
          </div>
          <div className="feature-box">
            <div className="feature-icon">🚀</div>
            <h3>Career Roadmap</h3>
            <p>Get a structured learning roadmap for your career goals.</p>
          </div>
        </div>
      </section>

      <footer id="about">
        <div className="logo">Career<span>Proof</span></div>
        <p>Building skills. Proving potential. Creating opportunities.</p>
        <small>© 2026 CareerProof. All rights reserved.</small>
      </footer>
    </div>
  )
}

export default App
