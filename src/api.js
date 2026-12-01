export async function signup({ username, email, password }) {
  const response = await fetch("/auth/signup", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ username, email, password }),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    const message = errorData.message || "Failed to sign up";
    throw new Error(message);
  }

  // Assuming the response contains the created user object
  return response.json();
}
