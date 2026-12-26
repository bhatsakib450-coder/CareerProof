
import { useEffect, useRef, useState } from 'react'
import { generateDiagnosticTest, submitDiagnosticTest } from './api'

function DiagnosticTest({
  onBack,
  onComplete,
  examName,
  subject = null,
  accessToken
}) {
  const [questions, setQuestions] = useState([])
  const [attemptId, setAttemptId] = useState(null)
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState({})
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [error, setError] = useState('')

  const started = useRef(false)

  useEffect(() => {
    if (started.current) return
    started.current = true

    async function loadTest() {
      try {
        if (!accessToken) {
          throw new Error('Your login session is missing. Please log in again.')
        }

        if (!examName) {
          throw new Error('Exam name is missing. Please select an exam first.')
        }

        const data = await generateDiagnosticTest(
          examName,
          20,
          subject,
          accessToken
        )

        if (!data.questions || data.questions.length === 0) {
          throw new Error('No questions were returned by the server.')
        }

        setQuestions(data.questions)
        setAttemptId(data.attempt_id)
      } catch (err) {
        setError(err.message || 'Unable to load the diagnostic test.')
      } finally {
        setLoading(false)
      }
    }

    loadTest()
  }, [examName, subject, accessToken])

  const question = questions[currentQuestion]

  const handleAnswer = (optionKey) => {
    setAnswers(previous => ({
      ...previous,
      [question.id]: optionKey
    }))
  }

  const handleSubmit = async () => {
    if (Object.keys(answers).length !== questions.length) {
      alert('Please answer all questions before submitting.')
      return
    }

    try {
      setSubmitting(true)
      setError('')

      const answerList = questions.map(q => ({
        question_id: q.id,
        selected_answer: answers[q.id]
      }))

      const data = await submitDiagnosticTest(
        attemptId,
        answerList,
        accessToken
      )

      setResult(data)

      if (onComplete) {
        onComplete(data)
      }
    } catch (err) {
      setError(err.message || 'Unable to submit the test.')
    } finally {
      setSubmitting(false)
    }
  }

  if (loading) {
    return (
      <div className="skill-gap-container">
        <div className="skill-gap-card">
          <h2>Preparing Your Diagnostic Test...</h2>
          <p>Please wait while CareerProof loads your questions.</p>
        </div>
      </div>
    )
  }

  if (error && questions.length === 0) {
    return (
      <div className="skill-gap-container">
        <div className="skill-gap-card">
          <h2>Unable to Start Test</h2>
          <p>{error}</p>
          <button onClick={onBack}>Go Back</button>
        </div>
      </div>
    )
  }

  if (result) {
    const subjectResults = result.subject_results || {}
    const answerReview = result.answer_review || []

    return (
      <div className="skill-gap-container">
        <div className="skill-gap-card">
          <h2>Diagnostic Test Result</h2>

          <h1>{result.score_percentage}%</h1>

          <p>
            You scored {result.correct_answers} out of {result.total_questions}
          </p>

          <h3>Subject-wise Performance</h3>

          {Object.entries(subjectResults).map(([name, details]) => (
            <div key={name} className="subject-result">
              <strong>{name}</strong>
              <p>
                {details.correct ?? 0} / {details.total ?? 0} correct
              </p>
            </div>
          ))}

          <h3>Answer Review</h3>

          {answerReview.map((item, index) => (
            <div key={index} className="question-review">
              <p>
                <strong>Q{index + 1}. {item.question}</strong>
              </p>

              <p>Your Answer: {item.your_answer || 'Not answered'}</p>

              <p>Correct Answer: {item.correct_answer}</p>

              <p>
                {item.is_correct ? 'Correct' : 'Incorrect'}
              </p>

              <p>{item.explanation}</p>
            </div>
          ))}

          <button onClick={onBack}>
            Back to Skill Gap Analyzer
          </button>
        </div>
      </div>
    )
  }

  if (!question) {
    return (
      <div className="skill-gap-container">
        <div className="skill-gap-card">
          <h2>No Questions Available</h2>
          <button onClick={onBack}>Go Back</button>
        </div>
      </div>
    )
  }

  return (
    <div className="skill-gap-container">
      <div className="skill-gap-card">
        <h2>CareerProof Diagnostic Test</h2>

        <p>Exam: {examName}</p>

        <p>
          Question {currentQuestion + 1} of {questions.length}
        </p>

        <div className="progress-bar">
          <div
            className="progress-fill"
            style={{
              width: `${((currentQuestion + 1) / questions.length) * 100}%`
            }}
          />
        </div>

        <h3>{question.subject}</h3>

        <p>
          <strong>Topic:</strong> {question.topic}
        </p>

        <p>
          <strong>Difficulty:</strong> {question.difficulty}
        </p>

        <h3>{question.question}</h3>

        <div className="options-list">
          {Object.entries(question.options || {}).map(([key, value]) => (
            <button
              key={key}
              className={
                answers[question.id] === key
                  ? 'selected-option'
                  : 'option-button'
              }
              onClick={() => handleAnswer(key)}
            >
              {key}. {value}
            </button>
          ))}
        </div>

        <div className="test-navigation">
          <button
            onClick={() => setCurrentQuestion(currentQuestion - 1)}
            disabled={currentQuestion === 0}
          >
            Previous
          </button>

          {currentQuestion < questions.length - 1 ? (
            <button
              onClick={() => setCurrentQuestion(currentQuestion + 1)}
            >
              Next
            </button>
          ) : (
            <button onClick={handleSubmit} disabled={submitting}>
              {submitting ? 'Submitting...' : 'Submit Test'}
            </button>
          )}
        </div>

        <p>
          Answered: {Object.keys(answers).length} / {questions.length}
        </p>

        {error && <p>{error}</p>}
      </div>
    </div>
  )
}

export default DiagnosticTest
