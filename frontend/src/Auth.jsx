
import { useState } from 'react'
import './Auth.css'
import { registerUser, loginUser } from './api'

function Auth({ onLogin }) {
  const [isLogin, setIsLogin] = useState(true)
  const [fullName, setFullName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)

  async function handleSubmit(e) {
    e.preventDefault()
    setMessage('')

    if (!isLogin && password !== confirmPassword) {
      setMessage('Passwords do not match!')
      return
    }

    setLoading(true)

    try {
      if (isLogin) {
        const data = await loginUser({ email, password })

        localStorage.setItem('access_token', data.access_token)

        onLogin(data.user)

      } else {
        const data = await registerUser({
          full_name: fullName,
          email,
          password
        })

        setMessage(`Account created successfully for ${data.full_name}! Please log in.`)
        setIsLogin(true)
        setPassword('')
        setConfirmPassword('')
      }
    } catch (error) {
      setMessage(error.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="auth-page">
      <div className="auth-card">
        <div className="auth-logo">
          Career<span>Proof</span>
        </div>

        <div className="auth-heading">
          <h1>{isLogin ? 'Welcome Back!' : 'Create Your Account'}</h1>
          <p>
            {isLogin
              ? 'Sign in to continue your career journey.'
              : 'Start building your future with CareerProof.'}
          </p>
        </div>

        <form onSubmit={handleSubmit}>
          {!isLogin && (
            <div className="auth-field">
              <label>Full Name</label>
              <input
                type="text"
                placeholder="Enter your full name"
                value={fullName}
                onChange={(e) => setFullName(e.target.value)}
                required
              />
            </div>
          )}

          <div className="auth-field">
            <label>Email Address</label>
            <input
              type="email"
              placeholder="Enter your email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
            />
          </div>

          <div className="auth-field">
            <label>Password</label>
            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
            />
          </div>

          {!isLogin && (
            <div className="auth-field">
              <label>Confirm Password</label>
              <input
                type="password"
                placeholder="Confirm your password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                required
              />
            </div>
          )}

          <button className="auth-submit" type="submit" disabled={loading}>
            {loading
              ? 'Please wait...'
              : isLogin
                ? 'Log In →'
                : 'Create Account →'}
          </button>
        </form>

        {message && (
          <p style={{ marginTop: '15px', color: '#2563eb' }}>
            {message}
          </p>
        )}

        <div className="auth-switch">
          {isLogin ? "Don't have an account?" : 'Already have an account?'}
          <button
            type="button"
            onClick={() => {
              setIsLogin(!isLogin)
              setMessage('')
            }}
          >
            {isLogin ? 'Sign Up' : 'Log In'}
          </button>
        </div>

        <p className="auth-footer">
          AI-Powered Career and Skill Intelligence Platform
        </p>
      </div>
    </div>
  )
}

export default Auth
