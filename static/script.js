const form = document.getElementById("authForm");
const toggleForm = document.getElementById("toggleForm");
const formTitle = document.getElementById("formTitle");
const formSubtitle = document.getElementById("formSubtitle");
const submitBtn = document.getElementById("submitBtn");
const messageBox = document.getElementById("messageBox");
let isLogin = true;

// If already logged in → redirect to dashboard
const token = localStorage.getItem("jwt_token");
if (token) {
  fetch(`/auth/verify?token=${token}`)
    .then(res => res.json())
    .then(data => {
      if (data.valid) window.location.href = "/dashboard";
    })
    .catch(() => {});
}

toggleForm.addEventListener("click", () => {
  isLogin = !isLogin;
  if (isLogin) {
    formTitle.textContent = "Login";
    formSubtitle.textContent = "Please enter your credentials to sign in securely.";
    submitBtn.textContent = "Login";
    toggleForm.textContent = "Register";
  } else {
    formTitle.textContent = "Register";
    formSubtitle.textContent = "Create an account by providing your details.";
    submitBtn.textContent = "Register";
    toggleForm.textContent = "Login";
  }
  messageBox.style.display = "none";
});

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const role = document.getElementById("role").value;
  const username = document.getElementById("username").value.trim();
  const password = document.getElementById("password").value.trim();

  if (!username || !password || !role) {
    showMessage("Please fill all fields", "err");
    return;
  }

  const endpoint = isLogin ? "/auth/login" : "/auth/register";
  const payload = { username, password, role };
  submitBtn.disabled = true;
  submitBtn.textContent = "Processing...";

  try {
    const res = await fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (res.ok) {
      showMessage(data.message, "ok");
      if (isLogin && data.token) {
        localStorage.setItem("jwt_token", data.token);
        setTimeout(() => (window.location.href = "/dashboard"), 1000);
      } else if (!isLogin) {
        setTimeout(() => (window.location.href = "/"), 1000);
      }
    } else {
      showMessage(data.error || "Something went wrong", "err");
    }
  } catch (err) {
    showMessage("Server unreachable. Please try again.", "err");
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = isLogin ? "Login" : "Register";
  }
});

function showMessage(msg, type) {
  messageBox.textContent = msg;
  messageBox.className = `message ${type}`;
  messageBox.style.display = "block";
}
