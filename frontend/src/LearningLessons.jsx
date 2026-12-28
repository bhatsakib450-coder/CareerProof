
import { useEffect, useState } from 'react'

const API_URL = 'https://https://careerproof-api.onrender.com'

const starterHTML = `<!DOCTYPE html>
<html>
<head>
  <title>My Mini Project</title>
</head>
<body>
  <h1>Welcome to My Website</h1>
  <p>Write your introduction here.</p>
</body>
</html>`

const starterCSS = `body {
  font-family: Arial, sans-serif;
  background: #f1f5f9;
  padding: 30px;
}

h1 {
  color: #1d4ed8;
}`

const starterJS = `console.log("My project is running!");`

// Keywords used to connect assessment skills with relevant lessons.
const skillKeywords = {
  HTML: ['html', 'semantic', 'markup', 'elements', 'forms'],
  CSS: ['css', 'stylesheet', 'styling', 'selectors', 'flexbox', 'grid'],
  JavaScript: ['javascript', 'java script', 'js', 'dom', 'events', 'functions', 'arrays', 'objects'],
  React: ['react', 'jsx', 'components', 'hooks', 'usestate', 'props'],
  'Responsive Web Design': ['responsive', 'media query', 'media queries', 'mobile', 'flexbox', 'css grid'],
  'Git and GitHub': ['git', 'github', 'version control', 'repository', 'commit'],
  'API Integration': ['api', 'fetch', 'axios', 'integration', 'http request'],
  Python: ['python', 'programming', 'variables', 'loops', 'functions'],
  SQL: ['sql', 'database', 'queries', 'postgresql', 'mysql'],
  'Database Management': ['database', 'sql', 'tables', 'relationships', 'postgresql'],
  'Backend Development': ['backend', 'server', 'api', 'routes'],
  'REST API': ['rest api', 'restful', 'api endpoints', 'http methods'],
  'Node.js': ['node.js', 'nodejs', 'node'],
  'Express.js': ['express.js', 'express', 'middleware'],
  Authentication: ['authentication', 'authorization', 'login', 'registration', 'jwt'],
  Java: ['java', 'object oriented', 'classes', 'inheritance'],
  'C++': ['c++', 'cpp'],
  'Data Analysis': ['data analysis', 'data cleaning', 'data analytics'],
  'Data Visualization': ['visualization', 'charts', 'graphs', 'dashboard'],
  Excel: ['excel', 'spreadsheet', 'worksheet'],
  'Power BI': ['power bi', 'business intelligence'],
  Statistics: ['statistics', 'statistical', 'probability'],
  'Data Cleaning': ['data cleaning', 'missing values', 'duplicate values'],
  Pandas: ['pandas', 'dataframe'],
  NumPy: ['numpy', 'numerical computing', 'arrays'],
  Tableau: ['tableau'],
  'Machine Learning': ['machine learning', 'ml', 'model training'],
  'Deep Learning': ['deep learning', 'neural network'],
  'Artificial Intelligence': ['artificial intelligence', 'ai'],
  TensorFlow: ['tensorflow'],
  'Scikit-learn': ['scikit-learn', 'sklearn'],
  'Neural Networks': ['neural network', 'neurons'],
  'Data Preprocessing': ['preprocessing', 'data preparation'],
  'Software Engineering': ['software engineering', 'software development'],
  'Data Structures': ['data structures', 'stack', 'queue', 'linked list', 'tree'],
  Algorithms: ['algorithms', 'sorting', 'searching'],
  Testing: ['testing', 'test cases', 'unit testing'],
  'Object Oriented Programming': ['object oriented', 'oop', 'inheritance', 'polymorphism'],
  'Problem Solving': ['problem solving', 'logic building'],
  'Software Testing': ['software testing', 'test cases', 'quality assurance'],
  'System Design': ['system design', 'architecture', 'scalability']
}

function normalizeText(value) {
  return String(value || '').toLowerCase().replace(/[^a-z0-9+#. ]/g, ' ')
}

function getSkillKeywords(skillName) {
  const exact = skillKeywords[skillName]

  if (exact) return exact

  return [normalizeText(skillName)]
}

function findAssessmentMatch(lesson, assessmentData) {
  const assessedSkills = assessmentData?.skillResults || []

  const lessonText = normalizeText([
    lesson.title,
    lesson.module_name,
    lesson.explanation,
    lesson.practical_exercise
  ].join(' '))

  const matches = assessedSkills.filter((skill) => {
    const keywords = getSkillKeywords(skill.skill_name)

    return keywords.some((keyword) => {
      const normalizedKeyword = normalizeText(keyword).trim()
      return normalizedKeyword.length > 0 &&
        lessonText.includes(normalizedKeyword)
    })
  })

  if (matches.length === 0) return null

  const priorityOrder = {
    High: 1,
    Medium: 2,
    Low: 3
  }

  return matches.sort(
    (a, b) =>
      (priorityOrder[a.priority] || 4) -
      (priorityOrder[b.priority] || 4)
  )[0]
}

function getPersonalizedTask(skill) {
  if (!skill) return null

  const skillName = skill.skill_name || 'this skill'
  const level = String(skill.current_level || 'Beginner')
  const priority = skill.priority || 'Medium'
  const recommendation = skill.recommendation ||
    `Improve your practical knowledge of ${skillName}.`

  const topics = Array.isArray(skill.topics)
    ? skill.topics
    : []

  let task = ''

  if (level.toLowerCase().includes('beginner') ||
      level.toLowerCase().includes('not studied')) {
    task = `Start with the fundamentals of ${skillName}. Create a small example, practise the basic concepts and explain what each part does.`
  } else if (level.toLowerCase().includes('intermediate')) {
    task = `Build a practical ${skillName} feature using concepts you already know. Add at least two features, test them and explain your implementation.`
  } else {
    task = `Complete a more challenging ${skillName} task. Build a realistic example, handle possible errors and improve the quality of your solution.`
  }

  if (topics.length > 0) {
    task += ` Focus on these topics: ${topics.slice(0, 3).join(', ')}.`
  }

  return {
    skillName,
    priority,
    level,
    recommendation,
    task
  }
}

function LearningLessons({ careerId, assessmentData }) {
  const [modules, setModules] = useState([])
  const [lessons, setLessons] = useState([])
  const [selectedLesson, setSelectedLesson] = useState(null)

  const [loading, setLoading] = useState(false)
  const [detailLoading, setDetailLoading] = useState(false)
  const [openingLessonId, setOpeningLessonId] = useState(null)

  const [error, setError] = useState('')
  const [saving, setSaving] = useState(false)

  const [progressMap, setProgressMap] = useState({})

  const [selectedAnswers, setSelectedAnswers] = useState({})
  const [quizSubmitted, setQuizSubmitted] = useState(false)
  const [exerciseDone, setExerciseDone] = useState(false)
  const [projectDone, setProjectDone] = useState(false)
  const [lessonCompleted, setLessonCompleted] = useState(false)

  const [htmlCode, setHtmlCode] = useState(starterHTML)
  const [cssCode, setCssCode] = useState(starterCSS)
  const [jsCode, setJsCode] = useState(starterJS)
  const [previewCode, setPreviewCode] = useState('')
  const [projectSubmitted, setProjectSubmitted] = useState(false)
  const [editorTab, setEditorTab] = useState('html')

  const getHeaders = () => {
    const token = localStorage.getItem('access_token')

    if (!token) {
      throw new Error('Login session expired. Please login again.')
    }

    return {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`
    }
  }

  const apiRequest = async (url, options = {}) => {
    const response = await fetch(url, {
      ...options,
      headers: {
        ...getHeaders(),
        ...options.headers
      }
    })

    if (!response.ok) {
      const message = await response.text()
      throw new Error(message || `Request failed: ${response.status}`)
    }

    return response.json()
  }

  const saveProgress = async (lessonId, progressData) => {
    return apiRequest(
      `${API_URL}/learning/lessons/${lessonId}/progress`,
      {
        method: 'POST',
        body: JSON.stringify(progressData)
      }
    )
  }

  // Load progress from database.
  const loadCareerProgress = async () => {
    if (!careerId) return {}

    try {
      const data = await apiRequest(
        `${API_URL}/learning/careers/${careerId}/progress`
      )

      const updatedMap = {}

      ;(data.lessons || []).forEach((item) => {
        const lessonId = item.lesson_id ?? item.id

        if (lessonId !== undefined && lessonId !== null) {
          updatedMap[String(lessonId)] = {
            ...item,
            is_completed: Boolean(
              item.is_completed ?? item.completed
            ),
            exercise_completed: Boolean(item.exercise_completed),
            mini_project_completed: Boolean(
              item.mini_project_completed
            )
          }
        }
      })

      setProgressMap(updatedMap)
      return updatedMap
    } catch (err) {
      console.error('Progress loading error:', err)
      return {}
    }
  }

  // Load lessons and modules.
  useEffect(() => {
    if (!careerId) return

    const loadLearningContent = async () => {
      setLoading(true)
      setError('')
      setLessons([])
      setModules([])
      setSelectedLesson(null)
      setProgressMap({})

      try {
        const data = await apiRequest(
          `${API_URL}/learning/careers/${careerId}/lessons`
        )

        const lessonList = data.lessons || []
        setLessons(lessonList)

        if (data.modules && data.modules.length > 0) {
          setModules(data.modules)
        } else {
          const grouped = {}

          lessonList.forEach((lesson) => {
            const name = lesson.module_name || 'Other Lessons'

            if (!grouped[name]) {
              grouped[name] = []
            }

            grouped[name].push(lesson)
          })

          setModules(
            Object.entries(grouped).map(([module_name, moduleLessons]) => ({
              module_name,
              total_lessons: moduleLessons.length,
              lessons: moduleLessons
            }))
          )
        }

        await loadCareerProgress()
      } catch (err) {
        setError(err.message || 'Unable to load learning content.')
      } finally {
        setLoading(false)
      }
    }

    loadLearningContent()
  }, [careerId])

  // Reset workspace when opening a lesson.
  const resetLessonWorkspace = () => {
    setSelectedAnswers({})
    setQuizSubmitted(false)
    setExerciseDone(false)
    setProjectDone(false)
    setLessonCompleted(false)

    setHtmlCode(starterHTML)
    setCssCode(starterCSS)
    setJsCode(starterJS)

    setPreviewCode('')
    setProjectSubmitted(false)
    setEditorTab('html')
  }

  // Open one lesson at a time.
  const openLesson = async (lessonId) => {
    if (
      selectedLesson?.id === lessonId &&
      !detailLoading
    ) {
      setSelectedLesson(null)
      setError('')
      return
    }

    setOpeningLessonId(lessonId)
    setDetailLoading(true)
    setError('')
    setSelectedLesson(null)

    resetLessonWorkspace()

    try {
      const [data, latestProgress] = await Promise.all([
        apiRequest(`${API_URL}/learning/lessons/${lessonId}`),
        loadCareerProgress()
      ])

      setSelectedLesson(data)

      const saved = latestProgress[String(lessonId)]

      if (saved) {
        setExerciseDone(Boolean(saved.exercise_completed))
        setProjectDone(Boolean(saved.mini_project_completed))
        setLessonCompleted(Boolean(saved.is_completed))
        setProjectSubmitted(Boolean(saved.mini_project_completed))
      }
    } catch (err) {
      setError(err.message || 'Unable to open this lesson.')
    } finally {
      setDetailLoading(false)
      setOpeningLessonId(null)
    }
  }

  const selectAnswer = (questionIndex, option) => {
    if (quizSubmitted) return

    setSelectedAnswers((previous) => ({
      ...previous,
      [questionIndex]: option
    }))
  }

  const quizQuestions = selectedLesson?.quiz || []

  const score = quizQuestions.reduce((total, question, index) => {
    return total + (
      selectedAnswers[index] === question.answer ? 1 : 0
    )
  }, 0)

  const quizPercentage = quizQuestions.length
    ? Math.round((score / quizQuestions.length) * 100)
    : 100

  const allQuestionsAnswered =
    quizQuestions.length > 0 &&
    quizQuestions.every((_, index) => selectedAnswers[index])

  const allTasksCompleted =
    exerciseDone &&
    projectDone &&
    (quizQuestions.length === 0 || quizSubmitted)

  // Overall course progress.
  const completedLessons = lessons.filter(
    (lesson) => progressMap[String(lesson.id)]?.is_completed
  ).length

  const totalLessons = lessons.length

  const overallPercentage = totalLessons
    ? Math.round((completedLessons / totalLessons) * 100)
    : 0

  // Module-wise progress.
  const getModuleProgress = (moduleLessons) => {
    const completed = moduleLessons.filter(
      (lesson) => progressMap[String(lesson.id)]?.is_completed
    ).length

    return {
      completed,
      total: moduleLessons.length,
      percentage: moduleLessons.length
        ? Math.round((completed / moduleLessons.length) * 100)
        : 0
    }
  }

  // Find the assessment priority associated with a lesson.
  const getLessonAssessment = (lesson) => {
    return findAssessmentMatch(lesson, assessmentData)
  }

  // Create a recommended list without changing the original course order.
  const recommendedLessons = lessons
    .map((lesson) => ({
      ...lesson,
      assessmentMatch: getLessonAssessment(lesson)
    }))
    .filter((lesson) => lesson.assessmentMatch)
    .sort((a, b) => {
      const order = { High: 1, Medium: 2, Low: 3 }

      const priorityDifference =
        (order[a.assessmentMatch.priority] || 4) -
        (order[b.assessmentMatch.priority] || 4)

      if (priorityDifference !== 0) return priorityDifference

      return Number(a.lesson_order || 0) - Number(b.lesson_order || 0)
    })

  const highRecommended = recommendedLessons.filter(
    item => item.assessmentMatch.priority === 'High'
  )

  const mediumRecommended = recommendedLessons.filter(
    item => item.assessmentMatch.priority === 'Medium'
  )

  const priorityColor = (priority) => {
    if (priority === 'High') return '#b91c1c'
    if (priority === 'Medium') return '#a16207'
    return '#15803d'
  }

  const runPreview = () => {
    const combinedCode = `
      ${htmlCode.replace(
        /<\/head>/i,
        `<style>${cssCode}</style></head>`
      )}
      <script>
        try {
          ${jsCode}
        } catch (error) {
          console.error(error);
        }
      <\/script>
    `

    setPreviewCode(combinedCode)
  }

  const handleExerciseChange = async (checked) => {
    const previousValue = exerciseDone
    setExerciseDone(checked)

    try {
      await saveProgress(selectedLesson.id, {
        exercise_completed: checked
      })

      await loadCareerProgress()
    } catch (err) {
      setExerciseDone(previousValue)
      setError(`Exercise could not be saved: ${err.message}`)
    }
  }

  const submitQuiz = async () => {
    if (!allQuestionsAnswered) return

    setSaving(true)
    setError('')

    try {
      await saveProgress(selectedLesson.id, {
        quiz_score: quizPercentage
      })

      setQuizSubmitted(true)
      await loadCareerProgress()
    } catch (err) {
      setError(`Quiz result could not be saved: ${err.message}`)
    } finally {
      setSaving(false)
    }
  }

  const submitProject = async () => {
    if (!htmlCode.trim()) {
      alert('Please write some HTML code before submitting.')
      return
    }

    setSaving(true)
    setError('')

    try {
      await apiRequest(
        `${API_URL}/learning/lessons/${selectedLesson.id}/submit-project`,
        {
          method: 'POST',
          body: JSON.stringify({
            html_code: htmlCode,
            css_code: cssCode,
            js_code: jsCode
          })
        }
      )

      await saveProgress(selectedLesson.id, {
        mini_project_completed: true
      })

      setProjectSubmitted(true)
      setProjectDone(true)

      await loadCareerProgress()
    } catch (err) {
      setError(`Project submission failed: ${err.message}`)
    } finally {
      setSaving(false)
    }
  }

  const completeLesson = async () => {
    if (!allTasksCompleted || lessonCompleted) return

    setSaving(true)
    setError('')

    try {
      await saveProgress(selectedLesson.id, {
        exercise_completed: true,
        quiz_score: quizQuestions.length ? quizPercentage : 100,
        mini_project_completed: true,
        is_completed: true
      })

      setLessonCompleted(true)
      await loadCareerProgress()
    } catch (err) {
      setError(`Lesson completion could not be saved: ${err.message}`)
    } finally {
      setSaving(false)
    }
  }

  // Lesson content.
  const renderLessonContent = () => {
    if (!selectedLesson) return null

    const matchedSkill = getLessonAssessment(selectedLesson)
    const personalizedTask = getPersonalizedTask(matchedSkill)

    return (
      <div style={{
        marginTop: '15px',
        padding: '22px',
        background: '#f8fafc',
        border: '1px solid #cbd5e1',
        borderRadius: '12px',
        gridColumn: '1 / -1'
      }}>
        <h2 style={{ color: '#172554' }}>
          {selectedLesson.title}
        </h2>

        <p style={{ color: '#2563eb', fontWeight: 'bold' }}>
          {selectedLesson.module_name} · Lesson {selectedLesson.lesson_order}
        </p>

        {matchedSkill && (
          <div style={{
            background: '#eff6ff',
            border: '1px solid #bfdbfe',
            padding: '15px',
            borderRadius: '9px',
            marginTop: '15px'
          }}>
            <strong style={{ color: '#1e40af' }}>
              Personalized Lesson Recommendation
            </strong>

            <p style={{ color: '#475569', marginBottom: '5px' }}>
              This lesson is connected to your assessed skill:
              {' '}<strong>{matchedSkill.skill_name}</strong>
            </p>

            <p style={{ margin: 0, color: priorityColor(matchedSkill.priority) }}>
              Priority: <strong>{matchedSkill.priority}</strong>
              {' '}· Current Level: <strong>{matchedSkill.current_level}</strong>
            </p>
          </div>
        )}

        <h3 style={{ color: '#172554' }}>1. Explanation</h3>

        <p style={{
          color: '#475569',
          lineHeight: '1.8',
          whiteSpace: 'pre-wrap'
        }}>
          {selectedLesson.explanation}
        </p>

        <h3 style={{ color: '#172554' }}>2. Code Example</h3>

        <pre style={{
          background: '#0f172a',
          color: '#e2e8f0',
          padding: '18px',
          borderRadius: '9px',
          overflowX: 'auto',
          whiteSpace: 'pre-wrap',
          lineHeight: '1.6'
        }}>
          <code>
            {selectedLesson.code_example || 'No code example available yet.'}
          </code>
        </pre>

        <h3 style={{ color: '#172554' }}>3. Practical Exercise</h3>

        <p style={{
          color: '#475569',
          lineHeight: '1.8',
          whiteSpace: 'pre-wrap'
        }}>
          {selectedLesson.practical_exercise || 'No practical exercise available yet.'}
        </p>

        {personalizedTask && (
          <div style={{
            background: '#fff7ed',
            border: '1px solid #fed7aa',
            borderRadius: '10px',
            padding: '18px',
            marginTop: '18px'
          }}>
            <h3 style={{
              color: '#9a3412',
              marginTop: 0
            }}>
              🎯 Your Personalized Practice Task
            </h3>

            <p style={{ color: '#7c2d12' }}>
              Skill: <strong>{personalizedTask.skillName}</strong>
            </p>

            <p style={{ color: '#7c2d12' }}>
              Assessment Priority: <strong>{personalizedTask.priority}</strong>
            </p>

            <p style={{
              color: '#7c2d12',
              lineHeight: '1.7'
            }}>
              {personalizedTask.task}
            </p>

            <h4 style={{ color: '#9a3412' }}>
              Recommended Improvement
            </h4>

            <p style={{
              color: '#7c2d12',
              lineHeight: '1.7',
              marginBottom: 0
            }}>
              {personalizedTask.recommendation}
                        </p>
          </div>
        )}

        <label style={{
          display: 'flex',
          alignItems: 'center',
          gap: '10px',
          marginTop: '12px',
          padding: '14px',
          background: exerciseDone ? '#dcfce7' : '#ffffff',
          border: '1px solid #cbd5e1',
          borderRadius: '8px',
          cursor: 'pointer'
        }}>
          <input
            type="checkbox"
            checked={exerciseDone}
            onChange={(e) => handleExerciseChange(e.target.checked)}
          />

          <strong style={{ color: '#172554' }}>
            I have completed the practical exercise
          </strong>
        </label>

        <h3 style={{ color: '#172554' }}>4. Quiz</h3>

        {quizQuestions.length > 0 ? (
          <>
            {quizQuestions.map((question, index) => (
              <div key={index} style={{
                background: '#ffffff',
                padding: '16px',
                borderRadius: '9px',
                marginTop: '14px',
                border: '1px solid #e2e8f0'
              }}>
                <strong style={{
                  color: '#172554',
                  display: 'block',
                  marginBottom: '14px'
                }}>
                  Q{index + 1}. {question.question}
                </strong>

                {question.options.map((option, optionIndex) => {
                  const isSelected = selectedAnswers[index] === option
                  const isCorrect = option === question.answer

                  let background = '#ffffff'
                  let borderColor = '#cbd5e1'
                  let textColor = '#334155'

                  if (quizSubmitted && isCorrect) {
                    background = '#dcfce7'
                    borderColor = '#16a34a'
                    textColor = '#166534'
                  } else if (quizSubmitted && isSelected && !isCorrect) {
                    background = '#fee2e2'
                    borderColor = '#dc2626'
                    textColor = '#991b1b'
                  } else if (isSelected) {
                    background = '#2563eb'
                    borderColor = '#2563eb'
                    textColor = '#ffffff'
                  }

                  return (
                    <button
                      key={optionIndex}
                      type="button"
                      disabled={quizSubmitted}
                      onClick={() => selectAnswer(index, option)}
                      style={{
                        display: 'block',
                        width: '100%',
                        textAlign: 'left',
                        padding: '13px 15px',
                        marginTop: '9px',
                        borderRadius: '8px',
                        border: `1px solid ${borderColor}`,
                        background,
                        color: textColor,
                        cursor: quizSubmitted ? 'default' : 'pointer',
                        fontSize: '15px',
                        fontWeight: isSelected ? 'bold' : 'normal'
                      }}
                    >
                      {String.fromCharCode(65 + optionIndex)}. {option}
                      {quizSubmitted && isCorrect ? ' ✓' : ''}
                      {quizSubmitted && isSelected && !isCorrect ? ' ✗' : ''}
                    </button>
                  )
                })}

                {quizSubmitted && (
                  <p style={{
                    color: selectedAnswers[index] === question.answer
                      ? '#15803d'
                      : '#dc2626',
                    fontWeight: 'bold',
                    marginTop: '12px'
                  }}>
                    {selectedAnswers[index] === question.answer
                      ? 'Correct answer!'
                      : `Correct answer: ${question.answer}`}
                  </p>
                )}
              </div>
            ))}

            {!quizSubmitted ? (
              <button
                type="button"
                disabled={!allQuestionsAnswered || saving}
                onClick={submitQuiz}
                style={{
                  marginTop: '18px',
                  padding: '13px 22px',
                  background: allQuestionsAnswered ? '#2563eb' : '#94a3b8',
                  color: '#ffffff',
                  border: 'none',
                  borderRadius: '8px',
                  cursor: allQuestionsAnswered ? 'pointer' : 'not-allowed',
                  fontWeight: 'bold'
                }}
              >
                {saving ? 'Saving...' : 'Submit Answers'}
              </button>
            ) : (
              <div style={{
                marginTop: '18px',
                padding: '16px',
                background: '#dbeafe',
                borderRadius: '9px',
                color: '#1e40af'
              }}>
                <h3 style={{ margin: 0 }}>Your Quiz Result</h3>

                <p style={{ fontSize: '20px', fontWeight: 'bold' }}>
                  {score} / {quizQuestions.length} Correct
                </p>

                <p>Score: {quizPercentage}%</p>
                <p>Quiz result saved successfully.</p>
              </div>
            )}
          </>
        ) : (
          <p style={{ color: '#64748b' }}>No quiz available yet.</p>
        )}

        <h3 style={{ color: '#172554' }}>5. Mini Project</h3>

        <p style={{
          color: '#475569',
          lineHeight: '1.8',
          whiteSpace: 'pre-wrap'
        }}>
          {selectedLesson.mini_project || 'No mini project available yet.'}
        </p>

        {/* Project Workspace */}
        <div style={{
          background: '#ffffff',
          padding: '18px',
          border: '1px solid #cbd5e1',
          borderRadius: '10px',
          marginTop: '15px'
        }}>
          <h3 style={{ color: '#172554', marginTop: 0 }}>
            💻 Project Workspace
          </h3>

          <p style={{ color: '#64748b' }}>
            Write your code below and run it to see your webpage.
          </p>

          <div style={{
            display: 'flex',
            gap: '8px',
            flexWrap: 'wrap',
            marginBottom: '12px'
          }}>
            {['html', 'css', 'js'].map((tab) => (
              <button
                key={tab}
                type="button"
                onClick={() => setEditorTab(tab)}
                style={{
                  padding: '9px 18px',
                  border: 'none',
                  borderRadius: '6px',
                  background: editorTab === tab ? '#2563eb' : '#e2e8f0',
                  color: editorTab === tab ? '#ffffff' : '#334155',
                  cursor: 'pointer',
                  fontWeight: 'bold'
                }}
              >
                {tab.toUpperCase()}
              </button>
            ))}
          </div>

          <textarea
            value={
              editorTab === 'html'
                ? htmlCode
                : editorTab === 'css'
                  ? cssCode
                  : jsCode
            }
            onChange={(e) => {
              setProjectSubmitted(false)
              setProjectDone(false)

              if (editorTab === 'html') {
                setHtmlCode(e.target.value)
              } else if (editorTab === 'css') {
                setCssCode(e.target.value)
              } else {
                setJsCode(e.target.value)
              }
            }}
            spellCheck={false}
            style={{
              width: '100%',
              minHeight: '260px',
              boxSizing: 'border-box',
              padding: '15px',
              background: '#0f172a',
              color: '#e2e8f0',
              border: '1px solid #334155',
              borderRadius: '8px',
              fontFamily: 'monospace',
              fontSize: '14px',
              lineHeight: '1.6',
              resize: 'vertical'
            }}
          />

          <button
            type="button"
            onClick={runPreview}
            style={{
              marginTop: '12px',
              padding: '12px 20px',
              background: '#2563eb',
              color: '#ffffff',
              border: 'none',
              borderRadius: '7px',
              cursor: 'pointer',
              fontWeight: 'bold'
            }}
          >
            ▶ Run Preview
          </button>

          <h3 style={{ color: '#172554', marginTop: '22px' }}>
            Live Preview
          </h3>

          {previewCode ? (
            <iframe
              title="Project Preview"
              srcDoc={previewCode}
              sandbox="allow-scripts"
              style={{
                width: '100%',
                height: '350px',
                border: '1px solid #cbd5e1',
                borderRadius: '8px',
                background: '#ffffff'
              }}
            />
          ) : (
            <div style={{
              padding: '30px',
              textAlign: 'center',
              background: '#f1f5f9',
              borderRadius: '8px',
              color: '#64748b'
            }}>
              Click Run Preview to see your project here.
            </div>
          )}

          <button
            type="button"
            onClick={submitProject}
            disabled={projectSubmitted || saving}
            style={{
              marginTop: '18px',
              padding: '12px 20px',
              background: projectSubmitted ? '#16a34a' : '#0f766e',
              color: '#ffffff',
              border: 'none',
              borderRadius: '7px',
              cursor: projectSubmitted ? 'default' : 'pointer',
              fontWeight: 'bold'
            }}
          >
            {saving
              ? 'Saving...'
              : projectSubmitted
                ? '✓ Project Submitted'
                : 'Submit Project'}
          </button>

          {projectSubmitted && (
            <p style={{ color: '#15803d', fontWeight: 'bold' }}>
              Project submitted and saved successfully in the database.
            </p>
          )}
        </div>

        {/* Complete Lesson */}
        <div style={{
          marginTop: '22px',
          padding: '18px',
          background: '#ffffff',
          border: '1px solid #cbd5e1',
          borderRadius: '9px'
        }}>
          <button
            type="button"
            disabled={!allTasksCompleted || lessonCompleted || saving}
            onClick={completeLesson}
            style={{
              padding: '13px 20px',
              background: lessonCompleted
                ? '#16a34a'
                : allTasksCompleted
                  ? '#2563eb'
                  : '#94a3b8',
              color: '#ffffff',
              border: 'none',
              borderRadius: '8px',
              cursor: allTasksCompleted && !lessonCompleted
                ? 'pointer'
                : 'not-allowed',
              fontWeight: 'bold'
            }}
          >
            {saving
              ? 'Saving...'
              : lessonCompleted
                ? '✓ Lesson Completed'
                : 'Mark Lesson Complete'}
          </button>

          {!allTasksCompleted && (
            <p style={{ color: '#64748b', fontSize: '13px' }}>
              Complete the practical exercise, quiz and mini project
              to finish this lesson.
            </p>
          )}

          {lessonCompleted && (
            <p style={{ color: '#15803d', fontWeight: 'bold' }}>
              Great work! Your lesson completion is saved in the database.
            </p>
          )}
        </div>
      </div>
    )
  }

  const careerName = assessmentData?.careerName || 'IT Career'

  return (
    <div style={{
      background: '#ffffff',
      padding: '25px',
      borderRadius: '14px',
      marginTop: '25px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.04)'
    }}>
      <h2 style={{ color: '#172554' }}>
        📚 {careerName} Learning Path
      </h2>

      <p style={{ color: '#64748b', lineHeight: '1.6' }}>
        Learn step by step through structured modules, practical exercises,
        quizzes and real projects.
      </p>

      {loading && <p>Loading learning modules...</p>}

      {error && (
        <p style={{
          color: '#dc2626',
          background: '#fee2e2',
          padding: '12px',
          borderRadius: '8px',
          whiteSpace: 'pre-wrap'
        }}>
          {error}
        </p>
      )}

      {/* Personalized Learning Recommendations */}
      {!loading && assessmentData && recommendedLessons.length > 0 && (
        <div style={{
          padding: '22px',
          marginTop: '20px',
          background: '#f8fafc',
          border: '1px solid #cbd5e1',
          borderRadius: '12px'
        }}>
          <h2 style={{ color: '#172554', marginTop: 0 }}>
            🎯 Your Personalized Learning Priorities
          </h2>

          <p style={{ color: '#64748b', lineHeight: '1.6' }}>
            These lessons are matched with your saved Skill Gap Assessment.
            Start with High Priority skills, then continue with Medium Priority skills.
          </p>

          {highRecommended.length > 0 && (
            <div style={{ marginTop: '18px' }}>
              <h3 style={{ color: '#b91c1c' }}>
                High Priority — Start First
              </h3>

              {highRecommended.map((lesson) => (
                <button
                  key={`high-${lesson.id}`}
                  type="button"
                  onClick={() => openLesson(lesson.id)}
                  style={{
                    display: 'block',
                    width: '100%',
                    textAlign: 'left',
                    marginTop: '9px',
                    padding: '13px',
                    background: '#fff1f2',
                    border: '1px solid #fecdd3',
                    borderRadius: '8px',
                    cursor: 'pointer',
                    color: '#881337'
                  }}
                >
                  <strong>{lesson.title}</strong>
                  <p style={{ margin: '6px 0 0', fontSize: '13px' }}>
                    Skill: {lesson.assessmentMatch.skill_name}
                    {' '}· {lesson.module_name}
                  </p>
                </button>
              ))}
            </div>
          )}

          {mediumRecommended.length > 0 && (
            <div style={{ marginTop: '20px' }}>
              <h3 style={{ color: '#a16207' }}>
                Medium Priority — Practise Next
              </h3>

              {mediumRecommended.map((lesson) => (
                <button
                  key={`medium-${lesson.id}`}
                  type="button"
                  onClick={() => openLesson(lesson.id)}
                  style={{
                    display: 'block',
                    width: '100%',
                    textAlign: 'left',
                    marginTop: '9px',
                    padding: '13px',
                    background: '#fffbeb',
                    border: '1px solid #fde68a',
                    borderRadius: '8px',
                    cursor: 'pointer',
                    color: '#78350f'
                  }}
                >
                  <strong>{lesson.title}</strong>
                  <p style={{ margin: '6px 0 0', fontSize: '13px' }}>
                    Skill: {lesson.assessmentMatch.skill_name}
                    {' '}· {lesson.module_name}
                  </p>
                </button>
              ))}
            </div>
          )}

          {recommendedLessons.length === 0 && (
            <p style={{ color: '#64748b' }}>
              No matching lessons were found for the assessed skills.
              Your complete course is still available below.
            </p>
          )}

          <p style={{
            color: '#64748b',
            fontSize: '12px',
            marginBottom: 0,
            marginTop: '18px'
          }}>
            Recommendations are based on matching your assessment skill names
            with the existing lesson content. Your original course order is unchanged.
          </p>
        </div>
      )}

      {/* Overall Course Progress */}
      {!loading && lessons.length > 0 && (
        <div style={{
          padding: '20px',
          marginTop: '18px',
          background: '#eff6ff',
          border: '1px solid #bfdbfe',
          borderRadius: '12px'
        }}>
          <div style={{
            display: 'flex',
            justifyContent: 'space-between',
            gap: '10px',
            flexWrap: 'wrap'
          }}>
            <strong style={{ color: '#1e3a8a' }}>
              Overall Course Progress
            </strong>

            <strong style={{ color: '#1d4ed8' }}>
              {overallPercentage}%
            </strong>
          </div>

          <div style={{
            width: '100%',
            height: '12px',
            background: '#dbeafe',
            borderRadius: '20px',
            marginTop: '12px',
            overflow: 'hidden'
          }}>
            <div style={{
              width: `${overallPercentage}%`,
              height: '100%',
              background: '#2563eb',
              borderRadius: '20px',
              transition: 'width 0.3s'
            }} />
          </div>

          <p style={{
            color: '#475569',
            marginBottom: 0,
            fontSize: '14px'
          }}>
            {completedLessons} of {totalLessons} lessons completed
          </p>
        </div>
      )}

      {/* Learning Modules */}
      {!loading && modules.length > 0 && (
        <div style={{ marginTop: '25px' }}>
          <h3 style={{ color: '#172554' }}>
            Your Learning Modules
          </h3>

          {modules.map((module, moduleIndex) => {
            const moduleLessons = module.lessons || []
            const moduleProgress = getModuleProgress(moduleLessons)

            return (
              <div
                key={module.module_name}
                style={{
                  marginTop: '18px',
                  padding: '18px',
                  border: '1px solid #cbd5e1',
                  borderRadius: '12px',
                  background: '#ffffff'
                }}
              >
                <div style={{
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                  gap: '12px',
                  flexWrap: 'wrap'
                }}>
                  <div>
                    <h3 style={{
                      color: '#172554',
                      margin: 0
                    }}>
                      Module {moduleIndex + 1}: {module.module_name}
                    </h3>

                    <p style={{
                      color: '#64748b',
                      margin: '7px 0 0',
                      fontSize: '14px'
                    }}>
                      {moduleProgress.completed} of {moduleProgress.total} lessons completed
                    </p>
                  </div>

                  <strong style={{
                    color: moduleProgress.percentage === 100
                      ? '#15803d'
                      : '#2563eb'
                  }}>
                    {moduleProgress.percentage}%
                  </strong>
                </div>

                <div style={{
                  width: '100%',
                  height: '8px',
                  background: '#e2e8f0',
                  borderRadius: '20px',
                  marginTop: '13px',
                  overflow: 'hidden'
                }}>
                  <div style={{
                    width: `${moduleProgress.percentage}%`,
                    height: '100%',
                    background: moduleProgress.percentage === 100
                      ? '#16a34a'
                      : '#3b82f6',
                    borderRadius: '20px'
                  }} />
                </div>

                {/* Lesson buttons and their content */}
                <div style={{
                  display: 'flex',
                  flexDirection: 'column',
                  gap: '12px',
                  marginTop: '16px'
                }}>
                  {moduleLessons.map((lesson) => {
                    const saved = progressMap[String(lesson.id)]
                    const completed = Boolean(saved?.is_completed)
                    const selected = selectedLesson?.id === lesson.id
                    const opening = openingLessonId === lesson.id
                    const assessed = getLessonAssessment(lesson)

                    return (
                      <div key={lesson.id}>
                        <button
                          type="button"
                          onClick={() => openLesson(lesson.id)}
                          style={{
                            width: '100%',
                            textAlign: 'left',
                            padding: '15px',
                            background: selected
                              ? '#dbeafe'
                              : completed
                                ? '#dcfce7'
                                : '#f8fafc',
                            border: selected
                              ? '2px solid #2563eb'
                              : completed
                                ? '1px solid #16a34a'
                                : assessed
                                  ? `1px solid ${priorityColor(assessed.priority)}`
                                  : '1px solid #cbd5e1',
                            borderRadius: '9px',
                            cursor: 'pointer',
                            color: '#172554'
                          }}
                        >
                          <strong>
                            Lesson {lesson.lesson_order}
                            {completed ? ' ✓ Completed' : ''}
                            {selected ? ' · Open' : ''}
                          </strong>

                          <p style={{
                            marginBottom: 0,
                            marginTop: '8px',
                            lineHeight: '1.5'
                          }}>
                            {lesson.title}
                          </p>

                          {assessed && (
                            <p style={{
                              color: priorityColor(assessed.priority),
                              fontSize: '12px',
                              fontWeight: 'bold',
                              marginBottom: 0
                            }}>
                              {assessed.priority} Priority · {assessed.skill_name}
                            </p>
                          )}

                          <p style={{
                            color: completed ? '#15803d' : '#64748b',
                            fontSize: '12px',
                            marginBottom: 0
                          }}>
                            {completed
                              ? 'Completed'
                              : selected
                                ? 'Currently Open'
                                : 'Click to Start Learning'}
                          </p>
                        </button>

                        {opening && (
                          <p style={{
                            color: '#2563eb',
                            padding: '12px',
                            margin: 0
                          }}>
                            Opening lesson...
                          </p>
                        )}

                        {selected && renderLessonContent()}
                      </div>
                    )
                  })}
                </div>
              </div>
            )
          })}
        </div>
      )}

      {!loading && lessons.length === 0 && !error && (
        <p style={{ color: '#64748b' }}>
          Learning content for this career is being prepared.
        </p>
      )}
    </div>
  )
}

export default LearningLessons
