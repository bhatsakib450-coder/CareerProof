
export const questionBank = [
  // GENERAL ENGLISH
  {
    id: 'ENG001',
    subject: 'General English',
    topic: 'Articles',
    difficulty: 'Easy',
    question: 'Choose the correct article: He is ___ honest man.',
    options: ['A', 'An', 'The', 'No article'],
    answer: 'An',
    explanation: 'Honest begins with a vowel sound, so we use An.'
  },
  {
    id: 'ENG002',
    subject: 'General English',
    topic: 'Prepositions',
    difficulty: 'Easy',
    question: 'She is good ___ mathematics.',
    options: ['In', 'At', 'On', 'For'],
    answer: 'At',
    explanation: 'The correct expression is good at.'
  },
  {
    id: 'ENG003',
    subject: 'General English',
    topic: 'Vocabulary',
    difficulty: 'Moderate',
    question: 'Choose the synonym of "Abundant".',
    options: ['Rare', 'Plentiful', 'Limited', 'Empty'],
    answer: 'Plentiful',
    explanation: 'Abundant means available in large quantities.'
  },
  {
    id: 'ENG004',
    subject: 'General English',
    topic: 'Active and Passive Voice',
    difficulty: 'Moderate',
    question: 'Choose the correct passive voice: "The teacher praised the student."',
    options: [
      'The student praised the teacher.',
      'The student was praised by the teacher.',
      'The student is praised by the teacher.',
      'The teacher was praised by the student.'
    ],
    answer: 'The student was praised by the teacher.',
    explanation: 'Simple past active voice changes to was/were + past participle.'
  },
  {
    id: 'ENG005',
    subject: 'General English',
    topic: 'Tenses',
    difficulty: 'Advanced',
    question: 'By the time we reached the station, the train ___.',
    options: ['Leaves', 'Has left', 'Had left', 'Was leaving'],
    answer: 'Had left',
    explanation: 'Past perfect describes an action completed before another past action.'
  },

  // GENERAL AWARENESS - JAMMU AND KASHMIR
  {
    id: 'GA001',
    subject: 'General Awareness (J&K Focus)',
    topic: 'Geography',
    difficulty: 'Easy',
    question: 'Which river flows through Srinagar city?',
    options: ['Chenab', 'Jhelum', 'Ravi', 'Tawi'],
    answer: 'Jhelum',
    explanation: 'The Jhelum River flows through Srinagar.'
  },
  {
    id: 'GA002',
    subject: 'General Awareness (J&K Focus)',
    topic: 'Geography',
    difficulty: 'Easy',
    question: 'Dal Lake is located in which city?',
    options: ['Jammu', 'Srinagar', 'Anantnag', 'Baramulla'],
    answer: 'Srinagar',
    explanation: 'Dal Lake is a famous lake in Srinagar.'
  },
  {
    id: 'GA003',
    subject: 'General Awareness (J&K Focus)',
    topic: 'Culture',
    difficulty: 'Moderate',
    question: 'What is the traditional Kashmiri woollen garment called?',
    options: ['Sherwani', 'Phiran', 'Dhoti', 'Angavastram'],
    answer: 'Phiran',
    explanation: 'The traditional Kashmiri garment is called a Pheran or Phiran.'
  },
  {
    id: 'GA004',
    subject: 'General Awareness (J&K Focus)',
    topic: 'History',
    difficulty: 'Moderate',
    question: 'Who was the first President of India?',
    options: [
      'Dr. S. Radhakrishnan',
      'Dr. Rajendra Prasad',
      'Jawaharlal Nehru',
      'Zakir Husain'
    ],
    answer: 'Dr. Rajendra Prasad',
    explanation: 'Dr. Rajendra Prasad was the first President of India.'
  },
  {
    id: 'GA005',
    subject: 'General Awareness (J&K Focus)',
    topic: 'Geography',
    difficulty: 'Advanced',
    question: 'Which of these rivers is a major tributary of the Jhelum?',
    options: ['Lidder', 'Godavari', 'Kaveri', 'Mahanadi'],
    answer: 'Lidder',
    explanation: 'The Lidder River is an important tributary of the Jhelum in Kashmir.'
  },

  // NUMERICAL AND REASONING ABILITY
  {
    id: 'NR001',
    subject: 'Numerical and Reasoning Ability',
    topic: 'Percentage',
    difficulty: 'Easy',
    question: 'What is 25% of 240?',
    options: ['40', '50', '60', '80'],
    answer: '60',
    explanation: '25% of 240 = 240 × 25/100 = 60.'
  },
  {
    id: 'NR002',
    subject: 'Numerical and Reasoning Ability',
    topic: 'Average',
    difficulty: 'Easy',
    question: 'Find the average of 10, 20 and 30.',
    options: ['15', '20', '25', '30'],
    answer: '20',
    explanation: 'Average = (10 + 20 + 30) / 3 = 20.'
  },
  {
    id: 'NR003',
    subject: 'Numerical and Reasoning Ability',
    topic: 'Number Series',
    difficulty: 'Moderate',
    question: 'Find the next number: 3, 6, 12, 24, ___.',
    options: ['36', '42', '48', '54'],
    answer: '48',
    explanation: 'Each number is multiplied by 2.'
  },
  {
    id: 'NR004',
    subject: 'Numerical and Reasoning Ability',
    topic: 'Ratio',
    difficulty: 'Moderate',
    question: 'The ratio of two numbers is 2:3 and their sum is 50. Find the smaller number.',
    options: ['10', '20', '25', '30'],
    answer: '20',
    explanation: 'Total parts = 5. One part = 50/5 = 10. Smaller number = 2 × 10 = 20.'
  },
  {
    id: 'NR005',
    subject: 'Numerical and Reasoning Ability',
    topic: 'Speed, Time and Distance',
    difficulty: 'Advanced',
    question: 'A car travels 150 km in 3 hours. What is its average speed?',
    options: ['40 km/h', '45 km/h', '50 km/h', '60 km/h'],
    answer: '50 km/h',
    explanation: 'Speed = Distance / Time = 150 / 3 = 50 km/h.'
  },

  // BASIC CONCEPTS OF COMPUTERS
  {
    id: 'BC001',
    subject: 'Basic Concepts of Computers',
    topic: 'Input Devices',
    difficulty: 'Easy',
    question: 'Which of the following is an input device?',
    options: ['Monitor', 'Printer', 'Keyboard', 'Speaker'],
    answer: 'Keyboard',
    explanation: 'A keyboard is used to enter data into a computer.'
  },
  {
    id: 'BC002',
    subject: 'Basic Concepts of Computers',
    topic: 'Operating Systems',
    difficulty: 'Easy',
    question: 'Which of the following is an operating system?',
    options: ['MS Word', 'Windows', 'Google Chrome', 'MS Excel'],
    answer: 'Windows',
    explanation: 'Windows is an operating system.'
  },
  {
    id: 'BC003',
    subject: 'Basic Concepts of Computers',
    topic: 'Memory',
    difficulty: 'Moderate',
    question: 'Which memory is volatile?',
    options: ['ROM', 'Hard Disk', 'RAM', 'DVD'],
    answer: 'RAM',
    explanation: 'RAM loses its stored data when power is switched off.'
  },
  {
    id: 'BC004',
    subject: 'Basic Concepts of Computers',
    topic: 'MS Excel',
    difficulty: 'Moderate',
    question: 'Which symbol is used to begin a formula in MS Excel?',
    options: ['+', '#', '=', '@'],
    answer: '=',
    explanation: 'Excel formulas begin with the equals sign.'
  },
  {
    id: 'BC005',
    subject: 'Basic Concepts of Computers',
    topic: 'Internet',
    difficulty: 'Advanced',
    question: 'What does URL stand for?',
    options: [
      'Uniform Resource Locator',
      'Universal Reference Link',
      'Unified Resource Location',
      'Uniform Reference Language'
    ],
    answer: 'Uniform Resource Locator',
    explanation: 'URL identifies the address of a resource on the internet.'
  }
]

export const subjects = [
  'General English',
  'General Awareness (J&K Focus)',
  'Numerical and Reasoning Ability',
  'Basic Concepts of Computers'
]

export const difficulties = [
  'Easy',
  'Moderate',
  'Advanced'
]
