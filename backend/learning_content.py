
def make_lesson(title, order, explanation, code, exercise, questions, project):
    return {
        "title": title,
        "lesson_order": order,
        "explanation": explanation,
        "code_example": code,
        "practical_exercise": exercise,
        "quiz": [
            {
                "question": q[0],
                "options": q[1],
                "answer": q[2]
            }
            for q in questions
        ],
        "mini_project": project
    }


FRONTEND_LEARNING_CONTENT = [

    # MODULE 1: HTML FUNDAMENTALS
    {
        "career_id": 2,
        "module_name": "HTML Fundamentals",
        "lessons": [
            make_lesson(
                "Introduction to HTML", 1,
                "HTML stands for HyperText Markup Language. It creates the structure of web pages using headings, paragraphs, images and links.",
                """<!DOCTYPE html>
<html>
<head><title>My First Page</title></head>
<body>
<h1>Hello World</h1>
<p>My first website.</p>
</body>
</html>""",
                "Create a page with one heading, one paragraph and a page title.",
                [
                    ("What does HTML stand for?", ["HyperText Markup Language", "HighText Machine Language", "HyperTool Multi Language"], "HyperText Markup Language"),
                    ("What is HTML used for?", ["Creating databases", "Structuring web pages", "Editing videos"], "Structuring web pages")
                ],
                "Create a personal introduction webpage with your name, education and hobbies."
            ),
            make_lesson(
                "HTML Elements and Tags", 2,
                "HTML elements are created using tags. Most elements have an opening tag, content and closing tag. Examples include h1, p, strong and em.",
                """<h1>Welcome</h1>
<h2>About Me</h2>
<p>I am learning HTML.</p>
<strong>Important Text</strong>
<em>Italic Text</em>""",
                "Create a webpage using h1, h2, p, strong and em tags.",
                [
                    ("Which tag creates the largest standard heading?", ["<h1>", "<h6>", "<p>"], "<h1>"),
                    ("Which tag creates a paragraph?", ["<div>", "<p>", "<br>"], "<p>")
                ],
                "Create an About Me webpage using different HTML elements."
            ),
            make_lesson(
                "HTML Links and Images", 3,
                "Links allow users to navigate between pages. The anchor tag uses href. Images use img and the src attribute specifies the image location. Alt text describes the image.",
                """<a href="https://www.google.com">Visit Google</a>
<img src="photo.jpg" alt="My Photo" width="200">""",
                "Add one website link and one image with alternative text.",
                [
                    ("Which tag creates a link?", ["<a>", "<href>", "<url>"], "<a>"),
                    ("Which attribute specifies an image location?", ["href", "src", "alt"], "src")
                ],
                "Create a photo gallery with three images and two website links."
            ),
            make_lesson(
                "HTML Lists and Tables", 4,
                "Lists organize information. ul creates an unordered list, ol creates an ordered list and li creates list items. Tables organize data into rows and columns.",
                """<ul><li>HTML</li><li>CSS</li></ul>
<ol><li>Learn HTML</li><li>Learn CSS</li></ol>
<table border="1">
<tr><th>Name</th><th>Course</th></tr>
<tr><td>Student</td><td>MCA</td></tr>
</table>""",
                "Create an ordered list, unordered list and student information table.",
                [
                    ("Which tag creates an ordered list?", ["<ul>", "<ol>", "<li>"], "<ol>"),
                    ("Which tag represents a table row?", ["<td>", "<tr>", "<table>"], "<tr>")
                ],
                "Create a student marksheet webpage with subjects and marks."
            ),
            make_lesson(
                "HTML Forms", 5,
                "Forms collect information from users. Common controls include text, email and password inputs, labels and submit buttons.",
                """<form>
<label>Name:</label>
<input type="text" required>
<label>Email:</label>
<input type="email" required>
<button type="submit">Register</button>
</form>""",
                "Create a registration form with name, email and password.",
                [
                    ("Which tag creates a form?", ["<input>", "<form>", "<button>"], "<form>"),
                    ("Which input type is used for email?", ["text", "password", "email"], "email")
                ],
                "Create a student registration form with name, email, phone, course and gender."
            )
        ]
    },

    # MODULE 2: CSS FUNDAMENTALS
    {
        "career_id": 2,
        "module_name": "CSS Fundamentals",
        "lessons": [
            make_lesson(
                "Introduction to CSS", 1,
                "CSS stands for Cascading Style Sheets. It controls the appearance of HTML pages, including colours, fonts, spacing and layout. CSS can be inline, internal or external.",
                """<h1 class="title">Welcome</h1>
<style>
.title {
    color: blue;
    font-family: Arial;
}
</style>""",
                "Apply a text colour, font family and background colour to an HTML page.",
                [
                    ("What does CSS stand for?", ["Cascading Style Sheets", "Computer Style System", "Creative Sheet Syntax"], "Cascading Style Sheets"),
                    ("What is CSS mainly used for?", ["Styling webpages", "Storing data", "Creating databases"], "Styling webpages")
                ],
                "Style your HTML About Me page using internal or external CSS."
            ),
            make_lesson(
                "CSS Selectors and Properties", 2,
                "Selectors choose HTML elements to style. Element selectors target tags, class selectors use a dot and ID selectors use a hash symbol.",
                """p { color: green; }
.card { background: lightblue; }
#heading { font-size: 30px; }""",
                "Create one element selector, one class selector and one ID selector.",
                [
                    ("Which symbol selects a class?", [".", "#", "*"], "."),
                    ("Which symbol selects an ID?", [".", "#", "&"], "#")
                ],
                "Create a profile card using different CSS selectors."
            ),
            make_lesson(
                "CSS Box Model", 3,
                "Every HTML element can be understood as a box. The CSS box model contains content, padding, border and margin. These properties control element size and spacing.",
                """div {
    width: 200px;
    padding: 20px;
    border: 2px solid black;
    margin: 15px;
}""",
                "Create two boxes and apply different padding, border and margin values.",
                [
                    ("Which property creates space inside the border?", ["margin", "padding", "outline"], "padding"),
                    ("Which property creates space outside the border?", ["margin", "padding", "content"], "margin")
                ],
                "Design a product card with padding, border and margin."
            ),
            make_lesson(
                "CSS Flexbox and Grid", 4,
                "Flexbox helps arrange items in a row or column. CSS Grid creates layouts using rows and columns. Both are useful for building structured page layouts.",
                """.container {
    display: flex;
    justify-content: center;
    gap: 15px;
}
.grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
}""",
                "Create a row of three cards using Flexbox and a two-column layout using Grid.",
                [
                    ("Which display value enables Flexbox?", ["block", "flex", "inline"], "flex"),
                    ("Which CSS system is designed for row and column layouts?", ["Grid", "Float", "Position"], "Grid")
                ],
                "Build a three-card services section using Flexbox or Grid."
            ),
            make_lesson(
                "CSS Colors, Typography and Effects", 5,
                "CSS provides colours, font sizes, font weights, borders, shadows and transitions. These properties improve readability and visual appearance.",
                """h1 {
    color: navy;
    font-size: 32px;
    text-shadow: 1px 1px 2px gray;
}
button {
    background: blue;
    color: white;
    border-radius: 8px;
}""",
                "Style a heading and button using colours, fonts, borders and shadows.",
                [
                    ("Which property changes text size?", ["font-size", "text-style", "text-space"], "font-size"),
                    ("Which property rounds corners?", ["border-radius", "margin", "opacity"], "border-radius")
                ],
                "Create a visually attractive landing page section with styled buttons and headings."
            )
        ]
    },

    # MODULE 3: JAVASCRIPT
    {
        "career_id": 2,
        "module_name": "JavaScript",
        "lessons": [
            make_lesson(
                "Introduction to JavaScript", 1,
                "JavaScript is a programming language used to add behaviour and interactivity to websites. It can respond to clicks, validate forms and update page content.",
                """let name = "Saqib";
console.log("Hello " + name);""",
                "Create a JavaScript variable containing your name and print a greeting.",
                [
                    ("JavaScript is mainly used to add what to websites?", ["Interactivity", "Database tables", "HTML tags"], "Interactivity"),
                    ("Which command prints a message in the console?", ["console.log()", "printHTML()", "showPage()"], "console.log()")
                ],
                "Create a greeting program that displays a welcome message."
            ),
            make_lesson(
                "Variables and Data Types", 2,
                "Variables store values. JavaScript commonly uses let and const. Data types include string, number, boolean, undefined and object.",
                """let age = 22;
const name = "Student";
let isLearning = true;
console.log(age, name, isLearning);""",
                "Create variables for your name, age, course and whether you are learning JavaScript.",
                [
                    ("Which keyword declares a block-scoped variable that can change?", ["let", "const", "fixed"], "let"),
                    ("Which data type represents true or false?", ["String", "Boolean", "Number"], "Boolean")
                ],
                "Create a student profile program using different data types."
            ),
            make_lesson(
                "Conditions and Loops", 3,
                "Conditions allow programs to make decisions using if, else and switch. Loops such as for and while repeat code while a condition is true.",
                """let marks = 75;
if (marks >= 40) {
    console.log("Pass");
} else {
    console.log("Fail");
}
for (let i = 1; i <= 5; i++) {
    console.log(i);
}""",
                "Write a program that checks pass or fail and prints numbers from 1 to 10.",
                [
                    ("Which statement checks a condition?", ["if", "for", "console"], "if"),
                    ("Which loop is commonly used when the number of repetitions is known?", ["for", "if", "switch"], "for")
                ],
                "Create a marks grading program using conditions and loops."
            ),
            make_lesson(
                "Functions and Arrays", 4,
                "Functions are reusable blocks of code. Arrays store multiple values in one variable. Array methods such as push and pop can add or remove items.",
                """function add(a, b) {
    return a + b;
}
let subjects = ["HTML", "CSS", "JavaScript"];
subjects.push("React");
console.log(add(5, 3), subjects);""",
                "Create a function that adds two numbers and an array of five subjects.",
                [
                    ("Which keyword defines a function?", ["function", "class", "return"], "function"),
                    ("Which method adds an item to the end of an array?", ["push()", "pop()", "shift()"], "push()")
                ],
                "Create a simple subject list program with add and display functionality."
            ),
            make_lesson(
                "DOM and Event Handling", 5,
                "The Document Object Model represents an HTML page as objects. JavaScript can select elements and change their content. Events respond to user actions such as clicks.",
                """<h2 id="message">Hello</h2>
<button id="btn">Click Me</button>
<script>
document.getElementById("btn").addEventListener("click", function() {
    document.getElementById("message").textContent = "Button clicked!";
});
</script>""",
                "Create a button that changes a heading when clicked.",
                [
                    ("What does DOM stand for?", ["Document Object Model", "Data Object Method", "Digital Output Mode"], "Document Object Model"),
                    ("Which event responds to a mouse click?", ["click", "changePage", "hoverText"], "click")
                ],
                "Build an interactive counter with increment and reset buttons."
            )
        ]
    },

    # MODULE 4: REACT.JS
    {
        "career_id": 2,
        "module_name": "React.js",
        "lessons": [
            make_lesson(
                "Introduction to React", 1,
                "React is a JavaScript library for building user interfaces. It allows developers to create reusable components and update the interface efficiently.",
                """import React from 'react';

function App() {
    return <h1>Hello React!</h1>;
}
export default App;""",
                "Create a basic React component that displays a welcome heading.",
                [
                    ("React is primarily used for building what?", ["User interfaces", "Databases", "Operating systems"], "User interfaces"),
                    ("React components are commonly written using which syntax?", ["JSX", "SQL", "XML only"], "JSX")
                ],
                "Create a simple React welcome page."
            ),
            make_lesson(
                "Components and JSX", 2,
                "Components are reusable pieces of a React interface. JSX allows HTML-like syntax inside JavaScript. Component names normally begin with a capital letter.",
                """function Welcome() {
    return <h2>Welcome to CareerProof</h2>;
}
export default Welcome;""",
                "Create two components: Header and Footer, and display them in App.",
                [
                    ("What is a React component?", ["Reusable UI part", "Database query", "CSS property"], "Reusable UI part"),
                    ("How should a React component name usually begin?", ["Capital letter", "Number", "Underscore only"], "Capital letter")
                ],
                "Build a webpage using Header, MainContent and Footer components."
            ),
            make_lesson(
                "Props and State", 3,
                "Props pass information from a parent component to a child component. State stores changing data inside a component. The useState hook manages state in function components.",
                """import { useState } from 'react';

function Counter() {
    const [count, setCount] = useState(0);
    return <button onClick={() => setCount(count + 1)}>
        Count: {count}
    </button>;
}""",
                "Create a counter component using useState.",
                [
                    ("What are props used for?", ["Passing data to components", "Styling pages", "Creating databases"], "Passing data to components"),
                    ("Which hook manages state?", ["useState", "useStyle", "useHTML"], "useState")
                ],
                "Build a counter with increment and decrement buttons."
            ),
            make_lesson(
                "Events and Conditional Rendering", 4,
                "React handles events such as onClick and onChange. Conditional rendering displays different content depending on state or other conditions.",
                """function Status({ loggedIn }) {
    return (
        <div>
            {loggedIn ? <h2>Welcome Back</h2> : <h2>Please Login</h2>}
        </div>
    );
}""",
                "Create a button that toggles between Login and Logout messages.",
                [
                    ("Which prop handles a click event in React?", ["onClick", "onclickHTML", "clickEvent"], "onClick"),
                    ("Which operator is commonly used for conditional rendering?", ["Ternary operator", "Addition", "Modulo only"], "Ternary operator")
                ],
                "Create a login status component with conditional messages."
            ),
            make_lesson(
                "Lists, Forms and useEffect", 5,
                "React can display lists using map(). Controlled forms use state to manage input values. The useEffect hook runs side effects such as loading data after rendering.",
                """import { useEffect, useState } from 'react';

function Subjects() {
    const [items, setItems] = useState(["HTML", "CSS"]);
    useEffect(() => {
        console.log("Component loaded");
    }, []);
    return <ul>{items.map(item => <li key={item}>{item}</li>)}</ul>;
}""",
                "Display a list of subjects using map() and create a controlled text input.",
                [
                    ("Which method commonly displays arrays in React?", ["map()", "pushHTML()", "select()"], "map()"),
                    ("Which hook handles side effects?", ["useEffect", "useColor", "usePage"], "useEffect")
                ],
                "Build a small React task list with an input and add button."
            )
        ]
    },

    # MODULE 5: GIT AND GITHUB
    {
        "career_id": 2,
        "module_name": "Git and GitHub",
        "lessons": [
            make_lesson(
                "Introduction to Git and GitHub", 1,
                "Git is a version control system that tracks changes in files. GitHub is an online platform for hosting Git repositories and collaborating with developers.",
                """git --version
git init
git status""",
                "Check whether Git is installed and initialize a repository in a practice folder.",
                [
                    ("What is Git?", ["Version control system", "Programming language", "Web browser"], "Version control system"),
                    ("What is GitHub commonly used for?", ["Hosting repositories", "Editing images", "Creating operating systems"], "Hosting repositories")
                ],
                "Create a local Git repository for a small HTML project."
            ),
            make_lesson(
                "Git Repository and Commits", 2,
                "A repository stores project files and their history. A commit records a snapshot of changes. The staging area lets you select changes before committing.",
                """git init
git add .
git commit -m "Initial commit"
git log""",
                "Create a repository, add a file and make your first commit.",
                [
                    ("Which command stages files?", ["git add", "git log", "git init"], "git add"),
                    ("Which command records a commit?", ["git commit", "git status", "git clone"], "git commit")
                ],
                "Create a project repository with at least three meaningful commits."
            ),
            make_lesson(
                "Branches and Merging", 3,
                "Branches allow developers to work on features separately. Merging combines changes from one branch into another. The main branch often contains the stable project.",
                """git branch feature
git switch feature
git switch main
git merge feature""",
                "Create a feature branch, make a change and merge it into main.",
                [
                    ("Why are branches useful?", ["Separate development work", "Delete all files", "Replace HTML"], "Separate development work"),
                    ("Which command combines branches?", ["git merge", "git status", "git init"], "git merge")
                ],
                "Create a feature branch for a new section of your portfolio and merge it."
            ),
            make_lesson(
                "GitHub Remote Repository", 4,
                "A remote repository is hosted online. Developers can push local commits to GitHub and pull changes from the remote repository.",
                """git remote add origin REPOSITORY_URL
git branch -M main
git push -u origin main
git pull origin main""",
                "Connect a local practice repository to a GitHub repository and push your code.",
                [
                    ("Which command uploads commits to a remote?", ["git push", "git pull", "git init"], "git push"),
                    ("Which command downloads and integrates remote changes?", ["git pull", "git add", "git commit"], "git pull")
                ],
                "Publish your portfolio project to a GitHub repository."
            ),
            make_lesson(
                "README and Collaboration", 5,
                "A README explains a project, its features and how to run it. Collaboration tools include issues, pull requests and code reviews.",
                """# My Portfolio
A personal portfolio website.

## Features
- About section
- Projects
- Contact information

## Technologies
HTML, CSS, JavaScript""",
                "Write a README file describing your project and its setup instructions.",
                [
                    ("What is a README used for?", ["Explaining a project", "Running a database", "Styling buttons"], "Explaining a project"),
                    ("What is a pull request used for?", ["Proposing code changes", "Deleting Git", "Changing passwords"], "Proposing code changes")
                ],
                "Prepare a professional GitHub repository with README, project files and screenshots."
            )
        ]
    },

    # MODULE 6: RESPONSIVE WEB DESIGN
    {
        "career_id": 2,
        "module_name": "Responsive Web Design",
        "lessons": [
            make_lesson(
                "Introduction to Responsive Design", 1,
                "Responsive web design makes websites adapt to different screen sizes, including mobile phones, tablets and desktops.",
                """<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>
img { max-width: 100%; height: auto; }
</style>""",
                "Add a viewport meta tag and make an image responsive.",
                [
                    ("What is responsive design?", ["Adapting to screen sizes", "Only desktop design", "Database design"], "Adapting to screen sizes"),
                    ("Which meta setting helps mobile layouts?", ["viewport", "charset only", "author"], "viewport")
                ],
                "Make your About Me page usable on both mobile and desktop."
            ),
            make_lesson(
                "Media Queries and Breakpoints", 2,
                "Media queries apply CSS based on device or viewport conditions. Breakpoints are screen widths where the layout changes.",
                """@media (max-width: 600px) {
    .container {
        flex-direction: column;
    }
}""",
                "Use a media query to change a two-column layout into one column on smaller screens.",
                [
                    ("Which CSS rule creates a media query?", ["@media", "@screen", "@responsive"], "@media"),
                    ("What does max-width check?", ["Maximum viewport width", "Font weight", "Image height"], "Maximum viewport width")
                ],
                "Create a responsive navigation and card layout."
            ),
            make_lesson(
                "Responsive Images and Units", 3,
                "Flexible layouts use relative units such as %, rem, em and vw. Responsive images should fit their containers without overflowing.",
                """img {
    max-width: 100%;
    height: auto;
}
.container {
    width: 90%;
    max-width: 1100px;
    margin: auto;
}""",
                "Replace fixed widths with flexible units and make images scale with their containers.",
                [
                    ("Which unit is relative to the root font size?", ["rem", "px", "cm"], "rem"),
                    ("Which property prevents an image from exceeding its container?", ["max-width", "min-height", "font-size"], "max-width")
                ],
                "Build a responsive image gallery that works on phone and desktop."
            ),
            make_lesson(
                "Mobile Navigation and Layout", 4,
                "Mobile-friendly navigation should be readable, accessible and easy to operate. Flexbox, Grid and media queries can rearrange navigation and content.",
                """nav {
    display: flex;
    gap: 15px;
}
@media (max-width: 600px) {
    nav {
        flex-direction: column;
    }
}""",
                "Create a navigation bar that changes to a vertical layout on small screens.",
                [
                    ("Which property changes the direction of Flexbox items?", ["flex-direction", "font-style", "text-align"], "flex-direction"),
                    ("Why is mobile navigation important?", ["Easy navigation on small screens", "To remove content", "To disable links"], "Easy navigation on small screens")
                ],
                "Create a responsive website header with navigation links."
            ),
            make_lesson(
                "Responsive Testing and Accessibility", 5,
                "Responsive pages should be tested at different viewport sizes. Accessibility includes meaningful labels, readable contrast, keyboard support and descriptive alternative text.",
                """<label for="email">Email</label>
<input id="email" type="email">
<img src="logo.png" alt="Company logo">""",
                "Add labels to form controls and alt text to images. Test your page at mobile and desktop widths.",
                [
                    ("What does alt text help describe?", ["Images", "Database tables", "CSS files"], "Images"),
                    ("Why test multiple screen sizes?", ["To find layout problems", "To delete styles", "To remove HTML"], "To find layout problems")
                ],
                "Audit your portfolio for responsive layout and basic accessibility."
            )
        ]
    },

    # MODULE 7: FRONTEND PRACTICAL PROJECTS
    {
        "career_id": 2,
        "module_name": "Frontend Practical Projects",
        "lessons": [
            make_lesson(
                "Project 1: Personal Portfolio", 1,
                "A portfolio presents your introduction, skills, education, projects and contact details. HTML creates the structure and CSS provides the design.",
                """<header><h1>My Portfolio</h1></header>
<section><h2>About Me</h2><p>Frontend Developer</p></section>
<section><h2>Skills</h2><p>HTML, CSS, JavaScript</p></section>""",
                "Plan the sections and create the HTML structure for a personal portfolio.",
                [
                    ("What is the purpose of a portfolio?", ["Showcase skills and projects", "Store passwords", "Run a database"], "Showcase skills and projects"),
                    ("Which language structures a portfolio page?", ["HTML", "SQL", "Python only"], "HTML")
                ],
                "Build a responsive personal portfolio with About, Skills, Projects and Contact sections."
            ),
            make_lesson(
                "Project 2: Calculator", 2,
                "A calculator project practises HTML controls, CSS layout and JavaScript event handling. It can support addition, subtraction, multiplication and division.",
                """function add(a, b) {
    return a + b;
}
console.log(add(10, 5));""",
                "Design a calculator interface and implement addition and subtraction.",
                [
                    ("Which language handles calculator logic in the browser?", ["JavaScript", "HTML", "CSS"], "JavaScript"),
                    ("Which symbol is used for multiplication in JavaScript?", ["*", "x", "#"], "*")
                ],
                "Build a calculator with number buttons, operators, clear and result display."
            ),
            make_lesson(
                "Project 3: To-Do Application", 3,
                "A to-do application allows users to add, display and remove tasks. It practises arrays, functions, DOM updates or React state.",
                """let tasks = [];
function addTask(task) {
    tasks.push(task);
}
addTask("Learn JavaScript");
console.log(tasks);""",
                "Create a task array and write functions to add and display tasks.",
                [
                    ("Which array method adds an item to the end?", ["push()", "pop()", "shift()"], "push()"),
                    ("What does a to-do app manage?", ["Tasks", "Images only", "Database servers"], "Tasks")
                ],
                "Build a to-do app with add, complete and delete task features."
            ),
            make_lesson(
                "Project 4: Weather App Interface", 4,
                "A weather interface displays information such as city, temperature and conditions. A real weather application can retrieve data from a weather API using fetch.",
                """async function loadData(url) {
    const response = await fetch(url);
    const data = await response.json();
    console.log(data);
}""",
                "Build the weather card interface and practise reading JSON from a sample data object.",
                [
                    ("Which browser function can request API data?", ["fetch()", "promptCSS()", "styleHTML()"], "fetch()"),
                    ("Which method converts a response body to JSON?", ["json()", "textColor()", "parseHTML()"], "json()")
                ],
                "Build a weather app interface with a city search field and weather information display."
            ),
            make_lesson(
                "Project 5: React Dashboard", 5,
                "A dashboard combines reusable components, state, lists and responsive layouts. React helps organize the interface into maintainable components.",
                """function StatCard({ title, value }) {
    return <div>
        <h3>{title}</h3>
        <p>{value}</p>
    </div>;
}""",
                "Create a reusable StatCard component and display three cards with different values.",
                [
                    ("What makes React components useful?", ["Reusability", "Replacing all CSS", "Storing files"], "Reusability"),
                    ("Which React feature passes data to a child component?", ["Props", "Media query", "Git branch"], "Props")
                ],
                "Build a responsive React dashboard with summary cards, navigation and a recent activity list."
            )
        ]
    }
]
