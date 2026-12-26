
import { questionBank, subjects } from './questionBank'

function shuffleArray(items) {
  const shuffled = [...items]

  for (let i = shuffled.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]]
  }

  return shuffled
}

export function generateTest(questionCount = 20) {
  const grouped = subjects.map(subject => ({
    subject,
    questions: shuffleArray(
      questionBank.filter(q => q.subject === subject)
    )
  }))

  const selected = []

  while (selected.length < questionCount) {
    let added = false

    for (const group of shuffleArray(grouped)) {
      if (group.questions.length > 0 && selected.length < questionCount) {
        selected.push(group.questions.pop())
        added = true
      }
    }

    if (!added) break
  }

  return shuffleArray(selected)
}
