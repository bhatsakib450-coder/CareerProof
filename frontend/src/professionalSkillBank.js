
export const professionalCareers = {
  "Full Stack Developer": {
    description: "Develops both frontend and backend parts of web applications.",

    skills: [
      {
        name: "HTML",
        requiredLevel: "Intermediate",
        topics: ["Semantic HTML", "Forms", "Accessibility"]
      },
      {
        name: "CSS",
        requiredLevel: "Intermediate",
        topics: ["Selectors", "Flexbox", "Grid", "Responsive Design"]
      },
      {
        name: "JavaScript",
        requiredLevel: "Advanced",
        topics: ["Variables", "Functions", "DOM", "Events", "Async JavaScript"]
      },
      {
        name: "React",
        requiredLevel: "Intermediate",
        topics: ["Components", "Props", "State", "Hooks", "API Integration"]
      },
      {
        name: "Python",
        requiredLevel: "Intermediate",
        topics: ["Data Types", "Functions", "OOP", "Exception Handling"]
      },
      {
        name: "Backend Development",
        requiredLevel: "Intermediate",
        topics: ["REST APIs", "HTTP", "Authentication", "Validation"]
      },
      {
        name: "Database",
        requiredLevel: "Intermediate",
        topics: ["SQL", "Database Design", "Relationships", "CRUD"]
      },
      {
        name: "Git and GitHub",
        requiredLevel: "Basic",
        topics: ["Git Basics", "Commits", "Branches", "GitHub"]
      }
    ]
  }
};

export const professionalSkillQuestions = [
  {
    id: "html_001",
    career: "Full Stack Developer",
    skill: "HTML",
    topic: "Semantic HTML",
    difficulty: "Easy",
    question: "Which HTML element is used to define the main content of a webpage?",
    options: {
      A: "<header>",
      B: "<main>",
      C: "<footer>",
      D: "<aside>"
    },
    correctAnswer: "B",
    explanation: "The main element represents the dominant content of a webpage."
  },
  {
    id: "css_001",
    career: "Full Stack Developer",
    skill: "CSS",
    topic: "Flexbox",
    difficulty: "Easy",
    question: "Which CSS property is used to create a Flexbox layout?",
    options: {
      A: "position: flex",
      B: "display: flex",
      C: "flex: display",
      D: "layout: flex"
    },
    correctAnswer: "B",
    explanation: "The display: flex declaration creates a flex container."
  },
  {
    id: "js_001",
    career: "Full Stack Developer",
    skill: "JavaScript",
    topic: "Variables",
    difficulty: "Easy",
    question: "Which keyword declares a block-scoped variable that can be reassigned?",
    options: {
      A: "const",
      B: "var",
      C: "let",
      D: "static"
    },
    correctAnswer: "C",
    explanation: "The let keyword declares a block-scoped variable that can be reassigned."
  },
  {
    id: "react_001",
    career: "Full Stack Developer",
    skill: "React",
    topic: "Components",
    difficulty: "Easy",
    question: "What is a React component?",
    options: {
      A: "A reusable part of the user interface",
      B: "A database table",
      C: "A CSS selector",
      D: "A server operating system"
    },
    correctAnswer: "A",
    explanation: "React components are reusable building blocks of user interfaces."
  },
  {
    id: "python_001",
    career: "Full Stack Developer",
    skill: "Python",
    topic: "Data Types",
    difficulty: "Easy",
    question: "Which Python data type stores key-value pairs?",
    options: {
      A: "List",
      B: "Tuple",
      C: "Set",
      D: "Dictionary"
    },
    correctAnswer: "D",
    explanation: "A Python dictionary stores data as key-value pairs."
  },
  {
    id: "backend_001",
    career: "Full Stack Developer",
    skill: "Backend Development",
    topic: "REST APIs",
    difficulty: "Easy",
    question: "Which HTTP method is commonly used to retrieve data from an API?",
    options: {
      A: "POST",
      B: "GET",
      C: "DELETE",
      D: "PATCH"
    },
    correctAnswer: "B",
    explanation: "GET requests retrieve a resource from a server."
  },
  {
    id: "database_001",
    career: "Full Stack Developer",
    skill: "Database",
    topic: "SQL",
    difficulty: "Easy",
    question: "Which SQL command is used to retrieve records from a table?",
    options: {
      A: "INSERT",
      B: "UPDATE",
      C: "SELECT",
      D: "DELETE"
    },
    correctAnswer: "C",
    explanation: "SELECT retrieves records from database tables."
  },
  {
    id: "git_001",
    career: "Full Stack Developer",
    skill: "Git and GitHub",
    topic: "Git Basics",
    difficulty: "Easy",
    question: "Which Git command records staged changes in the local repository?",
    options: {
      A: "git push",
      B: "git commit",
      C: "git pull",
      D: "git clone"
    },
    correctAnswer: "B",
    explanation: "git commit creates a commit containing staged changes."
  }
];
