
import { useEffect, useState } from 'react'
import LearningLessons from './LearningLessons'

const API_URL = 'https://https://careerproof-api.onrender.com'

const projectIdeas = {
  HTML: 'Build a personal portfolio website using semantic HTML.',
  CSS: 'Design a responsive portfolio with modern CSS layouts.',
  JavaScript: 'Build an interactive calculator and to-do application.',
  React: 'Create a React task management dashboard.',
  'Responsive Web Design': 'Build a mobile-friendly website.',
  'API Integration': 'Create a weather application using a public API.',
  'Git and GitHub': 'Create a GitHub repository and upload your project.',
  Python: 'Build a student management application using Python.',
  SQL: 'Create a student database and write queries.',
  'Backend Development': 'Build a REST API for a student management system.',
  'REST API': 'Develop CRUD APIs for managing student records.',
  'Database Management': 'Design a database for an online shopping system.',
  'Node.js': 'Build a backend service for a task management application.',
  'Express.js': 'Create REST endpoints using Express.js.',
  Authentication: 'Build a secure login and registration system.',
  Java: 'Create a library management application.',
  'C++': 'Build a student record management program.',
  'Data Analysis': 'Analyze a student performance dataset.',
  'Data Visualization': 'Create an interactive dashboard using charts.',
  Excel: 'Build a sales analysis report using Excel.',
  'Power BI': 'Create a business sales dashboard.',
  Statistics: 'Analyze a dataset and explain its statistical patterns.',
  'Data Cleaning': 'Clean and prepare a real-world CSV dataset.',
  Pandas: 'Analyze a CSV dataset using Python Pandas.',
  NumPy: 'Perform numerical analysis on a sample dataset.',
  Tableau: 'Create an interactive business intelligence dashboard.',
  'Machine Learning': 'Build a student performance prediction model.',
  'Deep Learning': 'Create an image classification model.',
  'Artificial Intelligence': 'Build a simple intelligent recommendation system.',
  TensorFlow: 'Train an image classification model using TensorFlow.',
  'Scikit-learn': 'Build a machine learning prediction model.',
  'Neural Networks': 'Create a simple neural network for classification.',
  'Data Preprocessing': 'Prepare a dataset for machine learning.',
  'Software Engineering': 'Develop a software project using proper development stages.',
  'Data Structures': 'Build searching and sorting programs.',
  Algorithms: 'Implement and compare common algorithms.',
  Testing: 'Write and execute test cases for an application.',
  'Object Oriented Programming': 'Build a banking application using OOP.',
  'Problem Solving': 'Create a collection of solved programming challenges.',
  'Software Testing': 'Prepare and execute a software testing plan.',
  'System Design': 'Design the architecture of a student management system.'
}

const careerProjects = {
  'Frontend Developer': [
    'Build a personal portfolio website.',
    'Create a responsive landing page.',
    'Build an interactive JavaScript to-do application.',
    'Create a React task management dashboard.',
    'Build a mobile-friendly multi-page website.',
    'Create a weather application using an API.',
    'Publish your portfolio project on GitHub.'
  ],
  'Frontend Development': [
    'Build a personal portfolio website.',
    'Create a responsive landing page.',
    'Build an interactive JavaScript to-do application.',
    'Create a React task management dashboard.',
    'Build a mobile-friendly multi-page website.',
    'Create a weather application using an API.',
    'Publish your portfolio project on GitHub.'
  ],
  'Backend Developer': [
    'Build a Python command-line application.',
    'Create a relational database for student records.',
    'Build REST APIs for a student management system.',
    'Create a backend service using Node.js.',
    'Implement login and registration functionality.',
    'Connect a backend application to PostgreSQL.',
    'Upload your backend project to GitHub.'
  ],
  'Backend Development': [
    'Build a Python command-line application.',
    'Create a relational database for student records.',
    'Build REST APIs for a student management system.',
    'Create a backend service using Node.js.',
    'Implement login and registration functionality.',
    'Connect a backend application to PostgreSQL.',
    'Upload your backend project to GitHub.'
  ],
  'Full Stack Developer': [
    'Build a personal portfolio website.',
    'Design a responsive website using CSS.',
    'Create an interactive JavaScript application.',
    'Build a React frontend dashboard.',
    'Create a Python application.',
    'Develop REST APIs for your application.',
    'Connect your application to a PostgreSQL database.',
    'Upload and manage your project using GitHub.'
  ],
  'Full Stack Development': [
    'Build a personal portfolio website.',
    'Design a responsive website using CSS.',
    'Create an interactive JavaScript application.',
    'Build a React frontend dashboard.',
    'Create a Python application.',
    'Develop REST APIs for your application.',
    'Connect your application to a PostgreSQL database.',
    'Upload and manage your project using GitHub.'
  ],
  'Data Analyst': [
    'Create a student marks analysis using Python.',
    'Clean a sample sales dataset.',
    'Analyze data using SQL queries.',
    'Prepare data reports using Excel.',
    'Create charts and visualizations using Python.',
    'Build an interactive Power BI dashboard.',
    'Publish your analysis project on GitHub.'
  ],
  'Data Analysis': [
    'Create a student marks analysis using Python.',
    'Clean a sample sales dataset.',
    'Analyze data using SQL queries.',
    'Prepare data reports using Excel.',
    'Create charts and visualizations using Python.',
    'Build an interactive Power BI dashboard.',
    'Publish your analysis project on GitHub.'
  ],
  'AI / ML Engineer': [
    'Build a Python data analysis program.',
    'Prepare and clean a machine learning dataset.',
    'Create a student performance prediction model.',
    'Train a classification model using Scikit-learn.',
    'Build an image classification model.',
    'Create a simple AI recommendation system.',
    'Publish your machine learning project on GitHub.'
  ],
  'Software Engineer': [
    'Build a programming project using Java or Python.',
    'Create searching and sorting algorithm programs.',
    'Build a student management application using OOP.',
    'Design a database for a software application.',
    'Create a software application with multiple modules.',
    'Write test cases and test your application.',
    'Maintain your project using Git and GitHub.'
  ],
  'Software Engineering': [
    'Build a programming project using Java or Python.',
    'Create searching and sorting algorithm programs.',
    'Build a student management application using OOP.',
    'Design a database for a software application.',
    'Create a software application with multiple modules.',
    'Write test cases and test your application.',
    'Maintain your project using Git and GitHub.'
  ]
}

function getProjectSuggestion(careerName, skillName, index) {
  if (projectIdeas[skillName]) return projectIdeas[skillName]

  const projects = careerProjects[careerName]
  if (projects && projects[index]) return projects[index]

  return `Build a practical mini-project using ${skillName} as part of your ${careerName} learning journey.`
}

function getProjectGuide(skillName, project) {
  const name = skillName.toLowerCase()

  if (name.includes('html')) {
    return {
      objective: 'Create the structure of a personal portfolio website using semantic HTML.',
      requirements: ['VS Code or another code editor', 'A web browser', 'Basic HTML knowledge'],
      steps: [
        'Create a project folder and an index.html file.',
        'Add the HTML document structure and page title.',
        'Create header, navigation, main and footer sections.',
        'Add About Me, Skills, Projects and Contact sections.',
        'Use headings, paragraphs, links, images and forms where needed.',
        'Check the page in your browser and correct any errors.'
      ],
      output: 'A properly structured personal portfolio webpage that opens in a browser.'
    }
  }

  if (name.includes('css') || name.includes('responsive')) {
    return {
      objective: 'Design an attractive, responsive webpage that works on mobile and desktop screens.',
      requirements: ['HTML and CSS files', 'VS Code', 'A web browser'],
      steps: [
        'Create an HTML page with header, content and footer.',
        'Create a separate style.css file and connect it.',
        'Add colours, fonts, spacing, borders and backgrounds.',
        'Use Flexbox or CSS Grid to arrange page sections.',
        'Add media queries for smaller screen sizes.',
        'Test the design at different browser window sizes.'
      ],
      output: 'A responsive webpage with a clean layout for mobile and desktop.'
    }
  }

  if (name.includes('javascript')) {
    return {
      objective: 'Build an interactive application that responds to user actions.',
      requirements: ['HTML', 'CSS', 'JavaScript', 'VS Code and a browser'],
      steps: [
        'Create index.html, style.css and script.js.',
        'Design the application interface using HTML and CSS.',
        'Select the required HTML elements using JavaScript.',
        'Add functions to handle user actions.',
        'Update the page dynamically when the user interacts.',
        'Test the application and fix errors.'
      ],
      output: 'A working interactive JavaScript application.'
    }
  }

  if (name.includes('react')) {
    return {
      objective: 'Build a small React application using reusable components and state.',
      requirements: ['Node.js and npm', 'React project', 'VS Code'],
      steps: [
        'Create or open a React project.',
        'Create separate components for the main sections.',
        'Build the user interface using JSX.',
        'Use useState to manage application data.',
        'Add event handlers for buttons and user actions.',
        'Run the application and test each feature.'
      ],
      output: 'A working React application with reusable components.'
    }
  }

  if (name.includes('python') || name.includes('java') || name.includes('c++')) {
    return {
      objective: `Develop a small programming application using ${skillName}.`,
      requirements: [`${skillName} programming environment`, 'VS Code or another code editor', 'Sample data for testing'],
      steps: [
        'Create a new program file.',
        'Plan the data and operations required by the application.',
        'Write the main program and required functions.',
        'Take input from the user where required.',
        'Display the result in a clear format.',
        'Run the program with different test inputs and fix errors.'
      ],
      output: `A working ${skillName} application that performs the selected task.`
    }
  }

  if (name.includes('sql') || name.includes('database')) {
    return {
      objective: 'Design a database and perform operations on its records.',
      requirements: ['PostgreSQL or MySQL', 'Database client or SQL editor', 'Sample records'],
      steps: [
        'Choose a simple system such as student or library management.',
        'Identify the required tables and their columns.',
        'Create the database and tables.',
        'Insert sample records.',
        'Write SELECT, UPDATE and DELETE queries.',
        'Use conditions, sorting and joins where appropriate.',
        'Check that the queries return the expected results.'
      ],
      output: 'A working database with sample records and tested SQL queries.'
    }
  }

  if (name.includes('api') || name.includes('backend') || name.includes('node') || name.includes('express')) {
    return {
      objective: 'Develop a backend service that allows an application to exchange data through API endpoints.',
      requirements: ['Python or Node.js environment', 'VS Code', 'API testing tool such as Postman'],
      steps: [
        'Create a backend project folder.',
        'Set up the application and required dependencies.',
        'Create routes for the required operations.',
        'Implement GET, POST, PUT and DELETE operations as needed.',
        'Connect the application to a database if required.',
        'Test the endpoints and check their responses.',
        'Fix errors and document the API routes.'
      ],
      output: 'A working backend API with tested endpoints.'
    }
  }

  if (name.includes('data') || name.includes('excel') || name.includes('power bi') || name.includes('tableau') || name.includes('pandas') || name.includes('numpy') || name.includes('statistics')) {
    return {
      objective: 'Study a sample dataset, find useful information and present the results clearly.',
      requirements: ['A sample CSV or Excel dataset', 'Python, Excel, Power BI or relevant tool', 'A computer'],
      steps: [
        'Choose a dataset related to students, sales or another simple topic.',
        'Open the dataset in your selected tool.',
        'Check for missing, duplicate or incorrect values.',
        'Clean and organize the data.',
        'Calculate useful summaries and comparisons.',
        'Create charts, tables or a dashboard.',
        'Write a short explanation of the findings.'
      ],
      output: 'A cleaned dataset with meaningful analysis and charts or a report.'
    }
  }

  if (name.includes('machine learning') || name.includes('deep learning') || name.includes('artificial intelligence') || name.includes('tensorflow') || name.includes('scikit') || name.includes('neural') || name.includes('preprocessing')) {
    return {
      objective: 'Build a small AI or machine learning experiment using a sample dataset.',
      requirements: ['Python', 'Jupyter Notebook or Google Colab', 'A sample dataset', 'Relevant ML library'],
      steps: [
        'Choose a simple problem, such as predicting student performance.',
        'Find or prepare a suitable dataset.',
        'Inspect and clean the data.',
        'Separate input features and target values.',
        'Train a suitable model using the selected library.',
        'Test the model using data it has not seen during training.',
        'Record the results and explain the model performance.'
      ],
      output: 'A working machine learning experiment with results and a short explanation.'
    }
  }

  if (name.includes('git') || name.includes('github')) {
    return {
      objective: 'Create a GitHub repository and maintain your project using version control.',
      requirements: ['Git installed', 'GitHub account', 'A project folder'],
      steps: [
        'Create or select a project folder.',
        'Initialize Git in the folder.',
        'Add your project files to version control.',
        'Create a commit with a meaningful message.',
        'Create a repository on GitHub.',
        'Connect your local project to the remote repository.',
        'Push your code and verify it appears on GitHub.'
      ],
      output: 'A GitHub repository containing your project and its version history.'
    }
  }

  if (name.includes('testing')) {
    return {
      objective: 'Prepare and execute test cases to check whether an application works correctly.',
      requirements: ['An existing application', 'Test case document', 'A browser or testing tool'],
      steps: [
        'Select an application or a module to test.',
        'List the important features.',
        'Write test cases with steps and expected results.',
        'Execute each test case.',
        'Record actual results and identify failures.',
        'Report issues and retest after corrections.'
      ],
      output: 'A test case report showing passed tests, failed tests and identified issues.'
    }
  }

  return {
    objective: `Practice ${skillName} by completing this practical project: ${project}`,
    requirements: [`Basic knowledge of ${skillName}`, 'VS Code or a suitable development tool', 'A computer'],
    steps: [
      `Understand the project and the role of ${skillName}.`,
      'Create a new project folder and prepare your working environment.',
      'Plan the main features and required components.',
      `Implement the project using ${skillName}.`,
      'Test the main features with sample inputs.',
      'Correct errors and improve the result.',
      'Save your final work and document what you learned.'
    ],
    output: `A completed mini-project demonstrating practical use of ${skillName}.`
  }
}

function CareerRoadmap({
  onPrevious,
  onNext,
  onDashboard,
  initialCareerId,
  assessmentData
}) {
  const [careers, setCareers] = useState([])
  const [selectedCareer, setSelectedCareer] = useState('')
  const [career, setCareer] = useState(null)
  const [completed, setCompleted] = useState({})
  const [activeProject, setActiveProject] = useState(null)
  const [loading, setLoading] = useState(true)
  const [roadmapLoading, setRoadmapLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    const loadCareers = async () => {
      try {
        const response = await fetch(`${API_URL}/professional-careers/`)
        if (!response.ok) throw new Error()

        const data = await response.json()
        setCareers(
          Array.isArray(data) ? data : data.careers || data.items || []
        )
      } catch {
        setError('Unable to connect to Backend.')
      } finally {
        setLoading(false)
      }
    }

    loadCareers()
  }, [])

  const loadRoadmap = async (careerId) => {
    setSelectedCareer(String(careerId || ''))
    setCareer(null)
    setActiveProject(null)
    setError('')

    try {
      const savedProgress = JSON.parse(
        localStorage.getItem(`roadmap_${careerId}`) || '{}'
      )
      setCompleted(savedProgress)
    } catch {
      setCompleted({})
    }

    if (!careerId) return

    setRoadmapLoading(true)

    try {
      const response = await fetch(
        `${API_URL}/professional-careers/${careerId}`
      )

      if (!response.ok) throw new Error()

      const data = await response.json()
      setCareer(data)
    } catch {
      setError('Unable to load roadmap. Please try again.')
    } finally {
      setRoadmapLoading(false)
    }
  }

  // Automatically open the career selected in Skill Gap Assessment.
  useEffect(() => {
    if (initialCareerId) {
      loadRoadmap(initialCareerId)
    }
  }, [initialCareerId])

  const toggleComplete = (index) => {
    const updated = {
      ...completed,
      [index]: !completed[index]
    }

    setCompleted(updated)

    localStorage.setItem(
      `roadmap_${selectedCareer}`,
      JSON.stringify(updated)
    )
  }

  const skills = career?.skills || []

  const completedCount = skills.filter(
    (_, index) => completed[index]
  ).length

  const progress = skills.length
    ? Math.round((completedCount / skills.length) * 100)
    : 0

  const assessedSkills = assessmentData?.skillResults || []

  const getAssessmentSkill = (skillName) => {
    return assessedSkills.find(
      item => item.skill_name?.toLowerCase() === skillName?.toLowerCase()
    )
  }

  const priorityColor = (priority) => {
    if (priority === 'High') return '#b91c1c'
    if (priority === 'Medium') return '#a16207'
    return '#15803d'
  }

  return (
    <div style={{
      minHeight: '100vh',
      background: '#f5f7fb',
      padding: '30px',
      fontFamily: 'Arial, sans-serif'
    }}>
      <div style={{ maxWidth: '1000px', margin: 'auto' }}>

        <h1 style={{ color: '#172554' }}>
          🚀 Career Roadmap
        </h1>

        <p style={{ color: '#64748b', lineHeight: '1.6' }}>
          Follow your learning journey, complete practical projects
          and track your career preparation.
        </p>

        <div style={{
          background: '#ffffff',
          padding: '25px',
          borderRadius: '14px',
          marginTop: '25px'
        }}>
          <h2 style={{ color: '#172554' }}>
            {initialCareerId ? 'Your Selected Career' : 'Choose Your Career'}
          </h2>

          {loading ? (
            <p>Loading career options...</p>
          ) : (
            <select
              value={selectedCareer}
              onChange={(e) => loadRoadmap(e.target.value)}
              style={{
                width: '100%',
                padding: '13px',
                border: '1px solid #cbd5e1',
                borderRadius: '8px',
                fontSize: '16px'
              }}
            >
              <option value="">Select an IT career</option>

              {careers.map((item) => (
                <option key={item.id} value={String(item.id)}>
                  {item.career_name}
                </option>
              ))}
            </select>
          )}

          {initialCareerId && assessmentData && (
            <p style={{
              color: '#15803d',
              marginTop: '12px',
              fontWeight: '600'
            }}>
              ✓ Career selected from your completed Skill Gap Assessment.
            </p>
          )}
        </div>

        {error && (
          <p style={{
            color: '#dc2626',
            background: '#fee2e2',
            padding: '15px',
            borderRadius: '8px',
            marginTop: '20px'
          }}>
            {error}
          </p>
        )}

        {roadmapLoading && (
          <p style={{ color: '#2563eb' }}>
            Preparing your roadmap...
          </p>
        )}

        {career && (
          <>
            <div style={{
              background: '#ffffff',
              padding: '25px',
              borderRadius: '14px',
              marginTop: '25px'
            }}>
              <h2 style={{ color: '#172554' }}>
                {career.career_name}
              </h2>

              <p style={{ color: '#64748b' }}>
                {career.description}
              </p>

              <h3 style={{ color: '#172554' }}>
                Your Learning Progress
              </h3>

              <h2 style={{ color: '#2563eb' }}>
                {progress}% Completed
              </h2>

              <div style={{
                height: '12px',
                background: '#e2e8f0',
                borderRadius: '10px',
                overflow: 'hidden'
              }}>
                <div style={{
                  width: `${progress}%`,
                  height: '100%',
                  background: '#16a34a',
                  transition: 'width 0.3s'
                }} />
              </div>

              <p style={{ color: '#64748b' }}>
                {completedCount} of {skills.length} skills completed
              </p>

              <p style={{
                color: '#64748b',
                fontSize: '13px',
                lineHeight: '1.6'
              }}>
                This progress represents the optional skill checklist below.
                Your structured lesson progress is tracked separately in the Learning Engine.
              </p>
            </div>

            {assessmentData && (
              <div style={{
                background: '#ffffff',
                padding: '25px',
                borderRadius: '14px',
                marginTop: '22px',
                border: '1px solid #bfdbfe'
              }}>
                <h2 style={{ color: '#172554', marginTop: 0 }}>
                  Your Assessment-Based Career Profile
                </h2>

                <p style={{ color: '#64748b' }}>
                  Based on your saved Skill Gap Assessment for {assessmentData.careerName}.
                </p>

                <div style={{
                  display: 'flex',
                  flexWrap: 'wrap',
                  gap: '12px'
                }}>
                  <div style={{
                    flex: '1 1 180px',
                    background: '#eff6ff',
                    padding: '17px',
                    borderRadius: '10px'
                  }}>
                    <p style={{ color: '#475569', margin: 0 }}>
                      Career Readiness
                    </p>
                    <h2 style={{ color: '#1d4ed8', marginBottom: 0 }}>
                      {assessmentData.overallReadiness}%
                    </h2>
                  </div>

                  <div style={{
                    flex: '1 1 150px',
                    background: '#fef2f2',
                    padding: '17px',
                    borderRadius: '10px'
                  }}>
                    <p style={{ color: '#475569', margin: 0 }}>
                      High Priority
                    </p>
                    <h2 style={{ color: '#b91c1c', marginBottom: 0 }}>
                      {assessmentData.highPriority}
                    </h2>
                  </div>

                  <div style={{
                    flex: '1 1 150px',
                    background: '#fefce8',
                    padding: '17px',
                    borderRadius: '10px'
                  }}>
                    <p style={{ color: '#475569', margin: 0 }}>
                      Medium Priority
                    </p>
                    <h2 style={{ color: '#a16207', marginBottom: 0 }}>
                      {assessmentData.mediumPriority}
                    </h2>
                  </div>

                  <div style={{
                    flex: '1 1 150px',
                    background: '#f0fdf4',
                    padding: '17px',
                    borderRadius: '10px'
                  }}>
                    <p style={{ color: '#475569', margin: 0 }}>
                      Low Priority
                    </p>
                    <h2 style={{ color: '#15803d', marginBottom: 0 }}>
                      {assessmentData.lowPriority}
                    </h2>
                  </div>
                </div>

                <p style={{
                  color: '#64748b',
                  fontSize: '13px',
                  marginTop: '15px'
                }}>
                  Assessment ID: {assessmentData.assessmentId}
                </p>
              </div>
            )}

            {/* Structured Learning Engine */}
            <div style={{ marginTop: '25px' }}>
              <LearningLessons
                careerId={selectedCareer}
                assessmentData={assessmentData}
              />
            </div>

            <h2 style={{
              color: '#172554',
              marginTop: '30px'
            }}>
              Your Personalized Skill Improvement Plan
            </h2>

            <p style={{ color: '#64748b', lineHeight: '1.7' }}>
              Review your assessed skill levels, focus on priority gaps
              and practise through the suggested projects.
            </p>

            {skills.map((skill, index) => {
              const skillName = skill.skill_name

              const project = getProjectSuggestion(
                career.career_name,
                skillName,
                index
              )

              const guide = getProjectGuide(skillName, project)
              const projectKey = `${selectedCareer}-${index}`
              const isProjectOpen = activeProject === projectKey

              const required = skill.required_level

              const requiredText =
                typeof required === 'number'
                  ? ['Not Studied', 'Basic', 'Intermediate', 'Advanced'][required]
                    || 'Not Specified'
                  : required

              const assessed = getAssessmentSkill(skillName)

              return (
                <div
                  key={skill.id || skillName || index}
                  style={{
                    background: '#ffffff',
                    padding: '22px',
                    borderRadius: '12px',
                    marginTop: '18px',
                    borderLeft: `5px solid ${
                      assessed ? priorityColor(assessed.priority) : '#2563eb'
                    }`
                  }}
                >
                  <p style={{
                    color: '#2563eb',
                    fontWeight: 'bold'
                  }}>
                    STEP {index + 1}
                  </p>

                  <h3 style={{ color: '#172554' }}>
                    {skillName}
                  </h3>

                  <p style={{ color: '#475569' }}>
                    Required Level: {requiredText}
                  </p>

                  {assessed && (
                    <div style={{
                      background: '#f8fafc',
                      border: '1px solid #e2e8f0',
                      borderRadius: '9px',
                      padding: '15px',
                      marginTop: '12px'
                    }}>
                      <h4 style={{ color: '#172554', marginTop: 0 }}>
                        Your Assessment Result
                      </h4>

                      <p style={{ color: '#475569' }}>
                        Your Current Level: <strong>{assessed.current_level}</strong>
                      </p>

                      <p style={{ color: '#475569' }}>
                        Skill Readiness: <strong>{assessed.readiness}%</strong>
                      </p>

                      <p style={{ color: '#475569' }}>
                        Status: <strong>{assessed.status}</strong>
                      </p>

                      <p style={{ color: '#475569' }}>
                        Priority:{' '}
                        <strong style={{
                          color: priorityColor(assessed.priority)
                        }}>
                          {assessed.priority}
                        </strong>
                      </p>

                      <div style={{
                        height: '9px',
                        background: '#e2e8f0',
                        borderRadius: '10px',
                        overflow: 'hidden'
                      }}>
                        <div style={{
                          width: `${assessed.readiness}%`,
                          height: '100%',
                          background: '#2563eb'
                        }} />
                      </div>

                      <h4 style={{ color: '#1e40af' }}>
                        Recommended Improvement
                      </h4>

                      <p style={{
                        color: '#475569',
                        lineHeight: '1.7'
                      }}>
                        {assessed.recommendation}
                      </p>
                    </div>
                  )}

                  <h4 style={{ color: '#172554' }}>
                    Topics to Learn
                  </h4>

                  <ul style={{
                    color: '#64748b',
                    lineHeight: '1.8'
                  }}>
                    {(skill.topics || []).map((topic, i) => (
                      <li key={i}>{topic}</li>
                    ))}
                  </ul>

                  <div style={{
                    background: '#eff6ff',
                    padding: '15px',
                    borderRadius: '8px',
                    marginTop: '15px'
                  }}>
                    <h4 style={{
                      color: '#1e40af',
                      marginTop: 0
                    }}>
                      💻 Practical Project
                    </h4>

                    <p style={{ color: '#475569' }}>
                      {project}
                    </p>

                    <button
                      onClick={() =>
                        setActiveProject(isProjectOpen ? null : projectKey)
                      }
                      style={{
                        background: '#2563eb',
                        color: '#ffffff',
                        border: 'none',
                        borderRadius: '7px',
                        padding: '11px 20px',
                        fontSize: '15px',
                        fontWeight: 'bold',
                        cursor: 'pointer',
                        marginTop: '8px'
                      }}
                    >
                      {isProjectOpen ? 'Close Project' : 'Start Project'}
                    </button>

                    {isProjectOpen && (
                      <div style={{
                        background: '#ffffff',
                        padding: '20px',
                        borderRadius: '10px',
                        marginTop: '18px',
                        border: '1px solid #bfdbfe'
                      }}>
                        <h3 style={{ color: '#172554' }}>
                          📘 Project Instructions
                        </h3>

                        <h4 style={{ color: '#1e40af' }}>
                          Project Title
                        </h4>
                        <p style={{ color: '#475569' }}>{project}</p>

                        <h4 style={{ color: '#1e40af' }}>
                          1. Objective
                        </h4>
                        <p style={{ color: '#475569', lineHeight: '1.7' }}>
                          {guide.objective}
                        </p>

                        <h4 style={{ color: '#1e40af' }}>
                          2. Requirements
                        </h4>
                        <ul style={{ color: '#475569', lineHeight: '1.8' }}>
                          {guide.requirements.map((item, i) => (
                            <li key={i}>{item}</li>
                          ))}
                        </ul>

                        <h4 style={{ color: '#1e40af' }}>
                          3. Step-by-step Instructions
                        </h4>
                        <ol style={{ color: '#475569', lineHeight: '1.9' }}>
                          {guide.steps.map((step, i) => (
                            <li key={i}>{step}</li>
                          ))}
                        </ol>

                        <h4 style={{ color: '#1e40af' }}>
                          4. Expected Output
                        </h4>
                        <p style={{ color: '#475569', lineHeight: '1.7' }}>
                          {guide.output}
                        </p>

                        <p style={{
                          color: '#166534',
                          background: '#f0fdf4',
                          padding: '12px',
                          borderRadius: '7px',
                          lineHeight: '1.6'
                        }}>
                          💡 Tip: Complete the project step by step.
                          Test your work before marking the skill as completed.
                        </p>
                      </div>
                    )}
                  </div>

                  <label style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '10px',
                    marginTop: '18px',
                    cursor: 'pointer',
                    color: '#166534',
                    fontWeight: 'bold'
                  }}>
                    <input
                      type="checkbox"
                      checked={!!completed[index]}
                      onChange={() => toggleComplete(index)}
                    />

                    Mark this skill as completed
                  </label>
                </div>
              )
            })}
          </>
        )}

        <div style={{
          display: 'flex',
          flexWrap: 'wrap',
          gap: '12px',
          marginTop: '30px',
          padding: '20px',
          background: '#ffffff',
          borderRadius: '12px'
        }}>
          <button
            onClick={onPrevious}
            style={{
              padding: '12px 20px',
              background: '#64748b',
              color: '#ffffff',
              border: 'none',
              borderRadius: '8px',
              cursor: 'pointer'
            }}
          >
            ← Previous: Skill Gap
          </button>

          <button
            onClick={onDashboard}
            style={{
              padding: '12px 20px',
              background: '#2563eb',
              color: '#ffffff',
              border: 'none',
              borderRadius: '8px',
              cursor: 'pointer'
            }}
          >
            Dashboard
          </button>

          <button
            onClick={onNext}
            style={{
              padding: '12px 20px',
              background: '#0d9488',
              color: '#ffffff',
              border: 'none',
              borderRadius: '8px',
              cursor: 'pointer'
            }}
          >
            Optional Next: Project Analyzer →
          </button>
        </div>

      </div>
    </div>
  )
}

export default CareerRoadmap
