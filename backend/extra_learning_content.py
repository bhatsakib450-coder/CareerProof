
def make_lesson(title, order, explanation, code, exercise, questions, project):
    return {
        "title": title,
        "lesson_order": order,
        "explanation": explanation,
        "code_example": code,
        "practical_exercise": exercise,
        "quiz": [
            {"question": q[0], "options": q[1], "answer": q[2]}
            for q in questions
        ],
        "mini_project": project
    }


def make_module(career_id, module_name, lessons):
    return {
        "career_id": career_id,
        "module_name": module_name,
        "lessons": lessons
    }


EXTRA_LEARNING_CONTENT = [

    # CAREER 1: FULL STACK DEVELOPER

    make_module(1, "Advanced Frontend and React", [
        make_lesson("Advanced JavaScript Concepts", 1,
            "Advanced JavaScript includes closures, callbacks, promises and modern syntax. These concepts help developers build interactive applications.",
            "const greet = (name) => `Hello ${name}`;\nconsole.log(greet('Saqib'));",
            "Create an arrow function that accepts two numbers and returns their sum.",
            [
                ("Which keyword declares a constant?", ["let", "const", "var"], "const"),
                ("Which syntax creates an arrow function?", ["=>", "->", "::"], "=>")
            ],
            "Build a JavaScript utility with functions for addition, subtraction and multiplication."),

        make_lesson("React Components and Props", 2,
            "React applications are divided into reusable components. Props allow one component to receive information from another component.",
            "function Welcome(props) {\n  return <h2>Hello {props.name}</h2>;\n}",
            "Create a Welcome component that displays a name received through props.",
            [
                ("What are React components?", ["Reusable UI parts", "Database tables", "CSS files"], "Reusable UI parts"),
                ("What are props used for?", ["Passing data", "Deleting files", "Styling only"], "Passing data")
            ],
            "Build a profile card component using name, role and location props."),

        make_lesson("React State and Events", 3,
            "State stores changing data inside a React component. Events allow users to interact with the application.",
            "const [count, setCount] = useState(0);\n<button onClick={() => setCount(count + 1)}>\n  {count}\n</button>",
            "Create a counter that increases when a button is clicked.",
            [
                ("Which hook manages state?", ["useState", "useRoute", "useFile"], "useState"),
                ("Which event handles a click?", ["onClick", "onLoad", "onSave"], "onClick")
            ],
            "Build a React counter with increase and decrease buttons."),

        make_lesson("React Hooks and useEffect", 4,
            "Hooks allow functional components to use React features. useEffect performs side effects such as fetching data or updating the document title.",
            "useEffect(() => {\n  document.title = 'Dashboard';\n}, []);",
            "Use useEffect to display a welcome message when a component loads.",
            [
                ("Which hook handles side effects?", ["useEffect", "useState", "useMemo"], "useEffect"),
                ("What does an empty dependency array indicate?", ["Run after initial mount", "Run every second", "Never run"], "Run after initial mount")
            ],
            "Create a dashboard component that updates its page title when opened."),

        make_lesson("Frontend API Integration Advanced Practice", 5,
            "Frontend applications communicate with backend services through APIs. Fetch can request data from a server and display it in the UI.",
            "fetch('/api/users')\n  .then(response => response.json())\n  .then(data => console.log(data));",
            "Fetch a sample list of users and display their names.",
            [
                ("What does fetch do?", ["Makes HTTP requests", "Creates tables", "Compiles CSS"], "Makes HTTP requests"),
                ("Which method converts a response to JSON?", ["json()", "textFile()", "convert()"], "json()")
            ],
            "Build a React page that loads and displays users from an API.")
    ]),

    make_module(1, "Full Stack Architecture and Deployment", [
        make_lesson("Client Server Architecture Advanced Concepts", 1,
            "A client sends requests to a server. The server processes the request and returns a response. This separation helps organize full stack applications.",
            "fetch('/api/status')\n  .then(res => res.json())\n  .then(data => console.log(data));",
            "Draw or describe how a browser communicates with a backend server.",
            [
                ("Who sends a request?", ["Client", "Database", "Compiler"], "Client"),
                ("Who processes backend logic?", ["Server", "Browser only", "CSS"], "Server")
            ],
            "Create a simple client-server architecture diagram for a web application."),

        make_lesson("Environment Variables and Configuration", 2,
            "Environment variables store configuration outside source code. They are useful for database URLs, API keys and deployment settings.",
            "import os\nDATABASE_URL = os.getenv('DATABASE_URL')",
            "Read an application setting from an environment variable.",
            [
                ("Why use environment variables?", ["External configuration", "Write HTML", "Create images"], "External configuration"),
                ("Should secret API keys be committed publicly?", ["Yes", "No", "Always"], "No")
            ],
            "Configure a sample application using environment variables."),

        make_lesson("Production Build and Optimization", 3,
            "A production build prepares an application for deployment. Optimization reduces unnecessary files and improves loading performance.",
            "npm run build",
            "Generate a production build of a sample frontend project.",
            [
                ("What is a production build?", ["Deployment-ready output", "A database backup", "A wireframe"], "Deployment-ready output"),
                ("Why optimize assets?", ["Improve performance", "Increase errors", "Remove functionality"], "Improve performance")
            ],
            "Prepare a frontend project for production deployment."),

        make_lesson("Full Stack Application Deployment", 4,
            "Deployment makes an application available to users through a hosting service. Frontend and backend services may be deployed separately.",
            "npm run build\n# Deploy the generated build folder",
            "Prepare a deployment checklist for a full stack project.",
            [
                ("What is deployment?", ["Making software available", "Deleting source code", "Writing a quiz"], "Making software available"),
                ("What is hosting?", ["Running an application online", "Editing a variable", "Formatting text"], "Running an application online")
            ],
            "Deploy a sample full stack application to a hosting platform."),

        make_lesson("Full Stack Capstone Project", 5,
            "A full stack capstone combines frontend, backend, database, authentication and deployment into one complete application.",
            "const project = {\n  frontend: 'React',\n  backend: 'FastAPI',\n  database: 'PostgreSQL'\n};",
            "Plan the pages, API endpoints and database tables for a complete application.",
            [
                ("What connects frontend and backend?", ["API", "Font", "Image"], "API"),
                ("Where is persistent application data stored?", ["Database", "Button", "CSS"], "Database")
            ],
            "Build a complete task management application with login, CRUD operations and database storage.")
    ]),

    # CAREER 3: BACKEND DEVELOPER

    make_module(3, "Advanced Backend Architecture", [
        make_lesson("REST API Design Principles", 1,
            "REST APIs use HTTP methods and resource-based URLs. Consistent endpoint design makes backend services easier to understand.",
            "@app.get('/users/{user_id}')\ndef get_user(user_id: int):\n    return {'user_id': user_id}",
            "Design GET, POST, PUT and DELETE endpoints for a product resource.",
            [
                ("Which method retrieves data?", ["GET", "POST", "DELETE"], "GET"),
                ("Which method commonly creates a resource?", ["POST", "GET", "HEAD"], "POST")
            ],
            "Design a REST API for managing products."),

        make_lesson("Middleware and Request Processing", 2,
            "Middleware runs during request processing. It can perform logging, authentication checks and other shared tasks.",
            "from fastapi import FastAPI, Request\napp = FastAPI()\n\n@app.middleware('http')\nasync def log_request(request: Request, call_next):\n    response = await call_next(request)\n    return response",
            "Create middleware that records the requested URL.",
            [
                ("When does middleware run?", ["During request processing", "Only during database backup", "Only in CSS"], "During request processing"),
                ("What does call_next do?", ["Passes request onward", "Deletes database", "Stops Python"], "Passes request onward")
            ],
            "Add request logging middleware to a FastAPI application."),

        make_lesson("Background Tasks and Async Programming", 3,
            "Asynchronous programming allows applications to handle waiting operations efficiently. Background tasks can process work after a response is returned.",
            "import asyncio\n\nasync def main():\n    await asyncio.sleep(1)\n    print('Task complete')",
            "Write an asynchronous function that waits and then prints a message.",
            [
                ("Which keyword defines an asynchronous function?", ["async", "static", "class"], "async"),
                ("Which keyword waits for an async operation?", ["await", "yield", "return"], "await")
            ],
            "Create a background task that records a notification."),

        make_lesson("Caching and Backend Performance", 4,
            "Caching stores frequently requested results temporarily. It can reduce repeated database queries and improve response times.",
            "cache = {}\n\ndef get_value(key):\n    return cache.get(key)",
            "Create a simple dictionary-based cache for frequently used values.",
            [
                ("What is caching?", ["Temporary result storage", "Deleting records", "Compiling code"], "Temporary result storage"),
                ("What can caching reduce?", ["Repeated queries", "All security", "All network traffic"], "Repeated queries")
            ],
            "Implement a simple caching layer for a frequently requested API result."),

        make_lesson("Backend Logging and Error Handling", 5,
            "Logging records application events. Error handling allows an application to respond safely when unexpected problems occur.",
            "import logging\nlogging.basicConfig(level=logging.INFO)\n\ntry:\n    result = 10 / 2\nexcept ZeroDivisionError:\n    logging.error('Invalid division')",
            "Handle a possible division-by-zero error and record it in a log.",
            [
                ("What is logging used for?", ["Recording events", "Styling pages", "Creating icons"], "Recording events"),
                ("Which block handles an exception?", ["except", "for", "import"], "except")
            ],
            "Add structured logging and error responses to a backend API.")
    ]),

    make_module(3, "Backend Integration and Advanced Security", [
        make_lesson("Database Transactions", 1,
            "A database transaction groups operations into one logical unit. Commit saves changes, while rollback cancels uncommitted changes.",
            "try:\n    db.add(record)\n    db.commit()\nexcept Exception:\n    db.rollback()",
            "Write a transaction that inserts a record and rolls back if an error occurs.",
            [
                ("Which command saves a transaction?", ["commit", "rollback", "close"], "commit"),
                ("Which command cancels uncommitted changes?", ["rollback", "commit", "flush"], "rollback")
            ],
            "Create a database operation with safe transaction handling."),

        make_lesson("Database Relationships and Joins", 2,
            "Relational databases connect tables through keys. Joins combine related records from different tables.",
            "SELECT users.name, orders.id\nFROM users\nJOIN orders ON users.id = orders.user_id;",
            "Write a query that lists customers with their orders.",
            [
                ("What connects related tables?", ["Keys", "Colors", "CSS classes"], "Keys"),
                ("Which SQL operation combines related rows?", ["JOIN", "DROP", "ALTER"], "JOIN")
            ],
            "Build a customer-order reporting query using SQL JOIN."),

        make_lesson("Role Based Access Control", 3,
            "Role Based Access Control assigns permissions based on user roles. For example, an administrator may manage users while a normal user can view personal records.",
            "def can_delete_user(role):\n    return role == 'admin'",
            "Create permission checks for admin and normal user roles.",
            [
                ("What does RBAC stand for?", ["Role Based Access Control", "Remote Backup Access Code", "Rapid Backend API Connection"], "Role Based Access Control"),
                ("Who should normally manage all users?", ["Admin", "Guest", "Anonymous visitor"], "Admin")
            ],
            "Implement role-based permissions in a sample API."),

        make_lesson("Secure File Uploads", 4,
            "File upload endpoints should validate file type, size and storage location. Secure validation helps prevent unsafe uploads.",
            "from pathlib import Path\n\nfilename = Path('report.pdf').name\nprint(filename)",
            "Create a validation checklist for file extension and upload size.",
            [
                ("Why validate uploaded files?", ["Reduce security risks", "Increase file size", "Disable users"], "Reduce security risks"),
                ("What should be checked?", ["Type and size", "Only color", "Screen brightness"], "Type and size")
            ],
            "Build a secure file upload endpoint with file type and size validation."),

        make_lesson("Backend Integration Capstone", 5,
            "A backend integration project connects APIs, database models, authentication and validation into a reliable service.",
            "@app.get('/health')\ndef health():\n    return {'status': 'ok'}",
            "Plan a backend service with authentication, database access and API documentation.",
            [
                ("What documents API endpoints?", ["OpenAPI", "JPEG", "CSS"], "OpenAPI"),
                ("What does a health endpoint report?", ["Service status", "User password", "Page color"], "Service status")
            ],
            "Build a secure REST API with database integration, authentication and automated tests.")
    ]),

    # CAREER 4: DATA ANALYST

    make_module(4, "Data Visualization and Statistics", [
        make_lesson("Data Visualization Fundamentals", 1,
            "Data visualization presents information through charts and graphs. It helps people identify patterns and communicate findings.",
            "import matplotlib.pyplot as plt\n\nplt.bar(['A', 'B'], [10, 20])\nplt.show()",
            "Create a bar chart showing sales for three products.",
            [
                ("Why use data visualization?", ["Understand patterns", "Delete data", "Encrypt files"], "Understand patterns"),
                ("Which chart compares categories?", ["Bar chart", "Audio chart", "Password chart"], "Bar chart")
            ],
            "Create a sales dashboard with bar and line charts."),

        make_lesson("Descriptive Statistics for Business Analysis", 2,
            "Descriptive statistics summarize data using measures such as mean, median, mode, minimum and maximum.",
            "import statistics\nvalues = [10, 20, 30]\nprint(statistics.mean(values))",
            "Calculate the mean and median of a small numerical dataset.",
            [
                ("What is the mean?", ["Average", "Largest value", "Smallest value"], "Average"),
                ("Which measure is the middle value?", ["Median", "Range", "Variance"], "Median")
            ],
            "Create a report summarizing the average and median of student marks."),

        make_lesson("Data Distribution and Outliers", 3,
            "A data distribution describes how values are spread. Outliers are unusually high or low observations that may affect analysis.",
            "import pandas as pd\ndata = pd.Series([10, 12, 11, 13, 100])\nprint(data.describe())",
            "Identify an unusually large value in a numerical dataset.",
            [
                ("What is an outlier?", ["Unusual observation", "Column name", "Data type"], "Unusual observation"),
                ("Which plot can show outliers?", ["Box plot", "Pie icon", "Text file"], "Box plot")
            ],
            "Analyze outliers in a sales dataset and explain their possible causes."),

        make_lesson("Correlation Analysis and Interpretation", 4,
            "Correlation measures the strength and direction of association between two numerical variables. Correlation alone does not prove causation.",
            "import pandas as pd\ndata = pd.DataFrame({'x':[1,2,3], 'y':[2,4,6]})\nprint(data.corr())",
            "Calculate correlation between study hours and test scores.",
            [
                ("What does correlation measure?", ["Association", "File size", "Password strength"], "Association"),
                ("Does correlation prove causation?", ["Yes", "No", "Always"], "No")
            ],
            "Study the relationship between advertising spending and sales."),

        make_lesson("Dashboard Design Principles", 5,
            "A dashboard combines important metrics and charts in one view. Clear labels, suitable charts and consistent formatting improve readability.",
            "metrics = {'sales': 12000, 'orders': 240}\nprint(metrics)",
            "Plan a dashboard with sales, orders and monthly growth metrics.",
            [
                ("What is a dashboard?", ["Visual summary of metrics", "Database password", "Programming language"], "Visual summary of metrics"),
                ("Why use clear labels?", ["Improve understanding", "Hide values", "Increase errors"], "Improve understanding")
            ],
            "Design a business dashboard showing key performance indicators.")
    ]),

    make_module(4, "Advanced SQL and Data Analytics", [
        make_lesson("Advanced SQL Aggregation", 1,
            "SQL aggregation summarizes groups of records using functions such as COUNT, SUM, AVG, MIN and MAX.",
            "SELECT department, AVG(salary)\nFROM employees\nGROUP BY department;",
            "Calculate the average salary for each department.",
            [
                ("Which function calculates an average?", ["AVG", "COUNT", "MAX"], "AVG"),
                ("Which clause groups records?", ["GROUP BY", "ORDER BY", "LIMIT"], "GROUP BY")
            ],
            "Create a departmental salary summary using SQL."),

        make_lesson("SQL Subqueries and CTEs", 2,
            "Subqueries are queries inside other queries. Common Table Expressions create named temporary result sets that make complex queries easier to read.",
            "WITH totals AS (\n  SELECT department, COUNT(*) AS total\n  FROM employees GROUP BY department\n)\nSELECT * FROM totals;",
            "Create a CTE that counts employees in each department.",
            [
                ("What does CTE stand for?", ["Common Table Expression", "Central Table Entry", "Column Type Engine"], "Common Table Expression"),
                ("Where can a subquery appear?", ["Inside another query", "Only in CSS", "Only in HTML"], "Inside another query")
            ],
            "Build a report using a CTE and a subquery."),

        make_lesson("Business Intelligence Fundamentals", 3,
            "Business Intelligence converts organizational data into reports and insights. It supports planning and evidence-based decisions.",
            "report = {'revenue': 50000, 'growth': 12}\nprint(report)",
            "Identify three metrics useful for a retail business.",
            [
                ("What does BI stand for?", ["Business Intelligence", "Backend Integration", "Basic Internet"], "Business Intelligence"),
                ("What does BI support?", ["Decision making", "Image editing", "Hardware repair"], "Decision making")
            ],
            "Prepare a business intelligence report for a small shop."),

        make_lesson("Data Storytelling and Reporting", 4,
            "Data storytelling combines data, visualizations and explanations. It helps an audience understand why a finding matters.",
            "finding = 'Sales increased by 15%'\nprint(finding)",
            "Write a short insight explaining a change in monthly sales.",
            [
                ("What does data storytelling combine?", ["Data and narrative", "Only passwords", "Only code"], "Data and narrative"),
                ("What should a report explain?", ["Important findings", "Every source file", "Only colors"], "Important findings")
            ],
            "Create an executive summary from a sales analysis."),

        make_lesson("Data Analyst Portfolio Project", 5,
            "A portfolio demonstrates analytical skills through real datasets, cleaning, queries, visualizations and clear conclusions.",
            "import pandas as pd\ndf = pd.read_csv('sales.csv')\nprint(df.head())",
            "Choose a public dataset and define three questions to investigate.",
            [
                ("What demonstrates analytical ability?", ["Completed projects", "Only certificates", "Desktop wallpaper"], "Completed projects"),
                ("What should an analysis include?", ["Evidence and conclusions", "Only guesses", "Only colors"], "Evidence and conclusions")
            ],
            "Build a complete sales analysis portfolio project with SQL, Python and a dashboard.")
    ]),

    make_module(4, "Data Quality and Predictive Analytics", [
        make_lesson("Data Quality Assessment", 1,
            "Data quality assessment checks completeness, accuracy, consistency and validity. Poor-quality data can lead to misleading conclusions.",
            "import pandas as pd\ndf = pd.DataFrame({'age':[20, None, 25]})\nprint(df.isnull().sum())",
            "Check missing values and duplicate rows in a dataset.",
            [
                ("What is data completeness?", ["Required values are present", "Data is colorful", "Files are compressed"], "Required values are present"),
                ("Which method checks missing values?", ["isnull()", "rename()", "sort_values()"], "isnull()")
            ],
            "Create a data quality report for a customer dataset."),

        make_lesson("Feature Engineering Basics", 2,
            "Feature engineering creates useful variables from existing data. Good features can improve the quality of analysis and predictive models.",
            "df['total'] = df['price'] * df['quantity']",
            "Create a total amount column from price and quantity.",
            [
                ("What is feature engineering?", ["Creating useful input variables", "Deleting all columns", "Changing monitor settings"], "Creating useful input variables"),
                ("What is a feature?", ["Input variable", "Only a chart", "A database password"], "Input variable")
            ],
            "Prepare useful features from a retail transactions dataset."),

        make_lesson("Time Series Analysis Basics", 3,
            "Time series data is collected over time. Analysis can reveal trends, seasonality and changes across dates.",
            "import pandas as pd\ndates = pd.date_range('2026-01-01', periods=3)\nprint(dates)",
            "Create a monthly sales dataset and identify its trend.",
            [
                ("What defines time series data?", ["Time order", "Random colors", "File extension"], "Time order"),
                ("What is seasonality?", ["Repeating pattern over time", "Missing password", "Database key"], "Repeating pattern over time")
            ],
            "Analyze monthly sales trends and prepare a simple forecast report."),

        make_lesson("Introduction to Predictive Analytics", 4,
            "Predictive analytics uses historical data and statistical or machine learning methods to estimate future outcomes.",
            "from sklearn.linear_model import LinearRegression\nmodel = LinearRegression()",
            "Describe a business problem that could benefit from prediction.",
            [
                ("What does predictive analytics estimate?", ["Future outcomes", "Past file names", "Screen size"], "Future outcomes"),
                ("What is used to train a model?", ["Historical data", "Only chart colors", "A web browser"], "Historical data")
            ],
            "Create a basic prediction project using historical sales data."),

        make_lesson("End-to-End Data Analytics Project", 5,
            "An end-to-end analytics project covers data collection, cleaning, exploration, analysis, visualization and recommendations.",
            "import pandas as pd\ndf = pd.read_csv('data.csv')\nprint(df.describe())",
            "Write a workflow for analyzing a dataset from start to finish.",
            [
                ("What is the first step in analysis?", ["Understand the data and question", "Publish a chart immediately", "Delete the dataset"], "Understand the data and question"),
                ("What should final recommendations use?", ["Analytical evidence", "Random guesses", "Unrelated opinions"], "Analytical evidence")
            ],
            "Complete an end-to-end analytics project with a cleaned dataset, SQL analysis, visual dashboard and written recommendations.")
    ]),

    # CAREER 5: AI/ML ENGINEER

    make_module(5, "Deep Learning and Neural Networks", [
        make_lesson("Neural Network Fundamentals", 1,
            "A neural network is a machine learning model inspired by connected processing units. It learns patterns through weights, biases and activation functions.",
            "import numpy as np\nweights = np.array([0.5, 0.8])\ninputs = np.array([1, 2])\nprint(np.dot(weights, inputs))",
            "Calculate a weighted sum using two inputs and two weights.",
            [
                ("What does a neural network learn?", ["Patterns", "File names", "Screen colors"], "Patterns"),
                ("What connects artificial neurons?", ["Weights", "HTML tags", "Folders"], "Weights")
            ],
            "Create a simple artificial neuron using NumPy."),

        make_lesson("Activation Functions", 2,
            "Activation functions introduce non-linearity into neural networks. Common examples include ReLU, sigmoid and tanh.",
            "def relu(x):\n    return max(0, x)\n\nprint(relu(-3))",
            "Implement ReLU and sigmoid functions in Python.",
            [
                ("What does ReLU return for negative input?", ["Zero", "Negative infinity", "Always one"], "Zero"),
                ("Why use activation functions?", ["Introduce non-linearity", "Delete weights", "Create database tables"], "Introduce non-linearity")
            ],
            "Compare ReLU and sigmoid outputs for different input values."),

        make_lesson("Forward Propagation", 3,
            "Forward propagation passes input values through network layers to generate a prediction. Each layer applies weights, biases and activation functions.",
            "import numpy as np\nx = np.array([1, 2])\nw = np.array([0.5, 0.2])\nprint(np.dot(x, w))",
            "Calculate the output of a simple neuron using input and weight arrays.",
            [
                ("What happens during forward propagation?", ["Inputs produce predictions", "Database is deleted", "Files are compressed"], "Inputs produce predictions"),
                ("What is the output of a network?", ["Prediction", "Folder", "Password"], "Prediction")
            ],
            "Implement a small forward propagation example using NumPy."),

        make_lesson("Loss Functions and Optimization", 4,
            "A loss function measures prediction error. Optimization algorithms adjust model parameters to reduce the loss during training.",
            "def mse(actual, predicted):\n    return sum((a-p)**2 for a,p in zip(actual,predicted)) / len(actual)",
            "Calculate mean squared error for actual and predicted values.",
            [
                ("What does a loss function measure?", ["Prediction error", "Dataset filename", "Model color"], "Prediction error"),
                ("What does optimization try to do?", ["Reduce loss", "Delete training data", "Increase missing values"], "Reduce loss")
            ],
            "Compare prediction errors using a mean squared error function."),

        make_lesson("Deep Learning Training Workflow", 5,
            "Deep learning training repeatedly performs forward propagation, loss calculation, backpropagation and parameter updates.",
            "for epoch in range(5):\n    print('Training epoch:', epoch + 1)",
            "Create a simple training loop that runs for five epochs.",
            [
                ("What is an epoch?", ["One complete pass through training data", "A database table", "A programming language"], "One complete pass through training data"),
                ("What is backpropagation used for?", ["Computing gradients", "Drawing charts", "Opening files"], "Computing gradients")
            ],
            "Document and implement a small neural network training workflow.")
    ]),

    make_module(5, "Natural Language Processing and AI Applications", [
        make_lesson("Natural Language Processing Basics", 1,
            "Natural Language Processing helps computers process human language. Applications include text classification, translation and sentiment analysis.",
            "text = 'Machine learning is useful'\nwords = text.lower().split()\nprint(words)",
            "Convert a sentence into lowercase word tokens.",
            [
                ("What does NLP process?", ["Human language", "Only images", "Hardware circuits"], "Human language"),
                ("What is tokenization?", ["Splitting text into tokens", "Deleting a database", "Training a screen"], "Splitting text into tokens")
            ],
            "Build a basic text preprocessing program in Python."),

        make_lesson("Text Classification and Sentiment", 2,
            "Text classification assigns categories to text. Sentiment analysis identifies whether text expresses positive, negative or neutral opinions.",
            "from sklearn.feature_extraction.text import CountVectorizer\ntexts = ['good product', 'bad product']\nvectorizer = CountVectorizer()\nprint(vectorizer.fit_transform(texts).toarray())",
            "Prepare three positive and three negative text examples.",
            [
                ("What is sentiment analysis?", ["Identifying opinion polarity", "Counting database tables", "Compressing images"], "Identifying opinion polarity"),
                ("What is text classification?", ["Assigning text categories", "Changing file names", "Drawing shapes"], "Assigning text categories")
            ],
            "Create a simple review sentiment classification project."),

        make_lesson("Word Embeddings and Text Representation", 3,
            "Word embeddings represent words as numerical vectors. Similar words can have related vector representations.",
            "from sklearn.feature_extraction.text import TfidfVectorizer\ntexts = ['data science', 'machine learning']\nprint(TfidfVectorizer().fit_transform(texts).shape)",
            "Convert a small collection of sentences into TF-IDF features.",
            [
                ("Why represent text numerically?", ["Models need numerical input", "Text must be deleted", "To change fonts"], "Models need numerical input"),
                ("What is TF-IDF used for?", ["Text feature weighting", "Image resizing", "Database backup"], "Text feature weighting")
            ],
            "Build a document similarity tool using TF-IDF."),

        make_lesson("AI Model Serving with APIs", 4,
            "Model serving makes a trained model available through an application interface. APIs allow other applications to send input and receive predictions.",
            "from fastapi import FastAPI\napp = FastAPI()\n\n@app.get('/predict')\ndef predict():\n    return {'prediction': 1}",
            "Create a sample prediction endpoint that returns a result.",
            [
                ("What does model serving do?", ["Makes models available for use", "Deletes model weights", "Creates HTML only"], "Makes models available for use"),
                ("What can an API return?", ["Prediction result", "Only source folders", "Only monitor settings"], "Prediction result")
            ],
            "Expose a sample machine learning prediction through a FastAPI endpoint."),

        make_lesson("AI Application Capstone", 5,
            "An AI application combines data preprocessing, a trained model, prediction logic and a user interface or API.",
            "prediction = {'label': 'positive', 'confidence': 0.91}\nprint(prediction)",
            "Plan an AI application including its dataset, model and user interface.",
            [
                ("What does an AI application need?", ["Data and model", "Only a logo", "Only a keyboard"], "Data and model"),
                ("What does inference mean?", ["Using a trained model for prediction", "Deleting training data", "Installing a font"], "Using a trained model for prediction")
            ],
            "Build a text classification application with a trained model and API.")
    ]),

    # CAREER 6: SOFTWARE ENGINEER

    make_module(6, "Advanced Programming and Design Patterns", [
        make_lesson("Object Oriented Design Principles", 1,
            "Object-oriented design organizes software around objects and classes. Encapsulation, inheritance and polymorphism help structure reusable code.",
            "class User:\n    def __init__(self, name):\n        self.name = name",
            "Create a class representing a bank account with a balance.",
            [
                ("What is a class?", ["Blueprint for objects", "Database password", "HTML page"], "Blueprint for objects"),
                ("What does encapsulation do?", ["Groups and protects data", "Deletes all methods", "Runs a browser"], "Groups and protects data")
            ],
            "Design a small banking system using object-oriented programming."),

        make_lesson("SOLID Design Principles", 2,
            "SOLID is a set of five design principles that encourage maintainable object-oriented software. They help reduce tight coupling and improve flexibility.",
            "class Printer:\n    def print_document(self, text):\n        print(text)",
            "Explain how a class can have one clear responsibility.",
            [
                ("What does S represent in SOLID?", ["Single Responsibility", "Software Runtime", "System Routing"], "Single Responsibility"),
                ("What is the goal of SOLID?", ["Maintainable design", "Larger files", "More duplication"], "Maintainable design")
            ],
            "Refactor a large class into smaller classes with separate responsibilities."),

        make_lesson("Common Design Patterns", 3,
            "Design patterns are reusable solutions to common software design problems. Examples include Factory, Singleton and Observer.",
            "class UserFactory:\n    def create(self, name):\n        return {'name': name}",
            "Create a simple factory function that creates user objects.",
            [
                ("What is a design pattern?", ["Reusable design solution", "A database record", "A CSS selector"], "Reusable design solution"),
                ("Which pattern creates objects?", ["Factory", "Observer", "Adapter"], "Factory")
            ],
            "Implement a small Factory pattern for creating application users."),

        make_lesson("Clean Code and Refactoring", 4,
            "Clean code is easy to read, understand and maintain. Refactoring improves code structure without changing its external behavior.",
            "def calculate_total(price, quantity):\n    return price * quantity",
            "Rewrite a poorly named function using meaningful variable names.",
            [
                ("What is refactoring?", ["Improving code structure", "Deleting requirements", "Changing hardware"], "Improving code structure"),
                ("What helps readability?", ["Meaningful names", "Unclear abbreviations", "Duplicate code"], "Meaningful names")
            ],
            "Refactor a small program to improve readability and reduce duplication."),

        make_lesson("Software Architecture Basics", 5,
            "Software architecture describes the major components of a system and how they interact. Common styles include layered and microservice architecture.",
            "project = {\n  'presentation': 'UI',\n  'business': 'Services',\n  'data': 'Database'\n}",
            "Draw a three-layer architecture for a library application.",
            [
                ("What does architecture describe?", ["System structure", "Only font size", "User password"], "System structure"),
                ("Which is an architecture style?", ["Layered architecture", "Bold text", "File extension"], "Layered architecture")
            ],
            "Design the architecture of a library management system.")
    ]),

    make_module(6, "Software Delivery and Maintenance", [
        make_lesson("Agile and Scrum Practices", 1,
            "Agile is an iterative approach to software development. Scrum organizes work into sprints with defined roles and events.",
            "sprint_tasks = ['Design', 'Develop', 'Test']\nfor task in sprint_tasks:\n    print(task)",
            "Prepare a one-week sprint backlog for a small application.",
            [
                ("What is a sprint?", ["Time-boxed work period", "Database table", "Programming operator"], "Time-boxed work period"),
                ("What is a backlog?", ["List of work items", "A code compiler", "A browser cache"], "List of work items")
            ],
            "Plan a Scrum sprint for developing a task management feature."),

        make_lesson("Continuous Integration Basics", 2,
            "Continuous Integration automatically checks code changes through builds and tests. It helps detect integration problems early.",
            "def add(a, b):\n    return a + b\n\nassert add(2, 3) == 5",
            "Write a simple automated test that can run during a code integration process.",
            [
                ("What does CI stand for?", ["Continuous Integration", "Code Installation", "Central Internet"], "Continuous Integration"),
                ("What can CI run automatically?", ["Builds and tests", "Only design meetings", "Only screenshots"], "Builds and tests")
            ],
            "Create a simple CI workflow that runs project tests on code changes."),

        make_lesson("Release Management and Versioning", 3,
            "Release management plans and controls software releases. Semantic versioning commonly uses major, minor and patch numbers.",
            "version = '1.2.3'\nprint(version)",
            "Choose version numbers for a breaking change and a bug fix.",
            [
                ("What is a software release?", ["Published software version", "A variable only", "A database query"], "Published software version"),
                ("Which version part commonly indicates a patch?", ["Third number", "First number", "Project name"], "Third number")
            ],
            "Prepare a release plan and version history for a sample application."),

        make_lesson("Monitoring and Maintenance", 4,
            "Software maintenance fixes defects and improves existing systems. Monitoring tracks availability, errors and performance.",
            "status = {'uptime': 99.9, 'errors': 2}\nprint(status)",
            "List three useful metrics for monitoring an online service.",
            [
                ("What is monitoring?", ["Observing system health", "Deleting source code", "Changing fonts"], "Observing system health"),
                ("What is maintenance?", ["Keeping software reliable", "Removing all tests", "Disabling updates"], "Keeping software reliable")
            ],
            "Create a monitoring and maintenance checklist for a deployed application."),

        make_lesson("Software Engineering Capstone", 5,
            "A software engineering capstone demonstrates requirements analysis, design, implementation, testing, documentation and maintenance planning.",
            "requirements = ['Login', 'Dashboard', 'Reports']\nprint(requirements)",
            "Write functional requirements for a small information system.",
            [
                ("What do requirements describe?", ["System needs", "Only colors", "Only file names"], "System needs"),
                ("Why document software?", ["Support understanding and maintenance", "Increase duplication", "Hide design"], "Support understanding and maintenance")
            ],
            "Develop a complete software project with documented requirements, architecture, tests and deployment.")
    ])
]
