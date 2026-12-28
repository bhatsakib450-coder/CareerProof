
const API_URL = "https://https://careerproof-api.onrender.com";

// Register User
export async function registerUser(userData) {
  const response = await fetch(`${API_URL}/register`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(userData),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Registration failed");
  }

  return data;
}

// Login User
export async function loginUser(userData) {
  const response = await fetch(`${API_URL}/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(userData),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Login failed");
  }

  return data;
}

// Generate Diagnostic Test
export async function generateDiagnosticTest(
  examName,
  questionCount,
  subject,
  accessToken
) {
  const params = new URLSearchParams({
    exam_name: examName,
    question_count: String(questionCount),
  });

  if (subject) {
    params.append("subject", subject);
  }

  const response = await fetch(
    `${API_URL}/generate-diagnostic-test?${params.toString()}`,
    {
      method: "POST",
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    }
  );

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Failed to generate diagnostic test");
  }

  return data;
}

// Submit Diagnostic Test
export async function submitDiagnosticTest(
  attemptId,
  answers,
  accessToken
) {
  const response = await fetch(`${API_URL}/submit-diagnostic-test`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${accessToken}`,
    },
    body: JSON.stringify({
      attempt_id: attemptId,
      answers: answers,
    }),
  });

  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || "Failed to submit diagnostic test");
  }

  return data;
}
