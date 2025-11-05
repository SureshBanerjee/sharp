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
    // If running against a static server (Live Server) some endpoints will 405.
    // Fall back to a client-side simulation in that case.
    if (res.status === 405) {
      // simulate login success for static/demo mode
      const redirectUrl = `/templates/${role}.html`;
      localStorage.setItem("jwt_token", "demo-token");
      localStorage.setItem("username", username);
      localStorage.setItem("user_role", role);
      showMessage("Offline mode: logged in (demo)", "ok");
      setTimeout(() => (window.location.href = redirectUrl), 800);
      return;
    }

    const data = await res.json();

    if (res.ok) {
      showMessage(data.message, "ok");
      if (isLogin && data.token) {
        localStorage.setItem("jwt_token", data.token);
        localStorage.setItem("user_role", data.role);
        
        // Redirect based on role
        const redirectUrl = data.redirect_url || "/dashboard";
        setTimeout(() => (window.location.href = redirectUrl), 1000);
      } else if (!isLogin) {
        setTimeout(() => (window.location.href = "/"), 1000);
      }
    } else {
      showMessage(data.error || "Something went wrong", "err");
    }
  } catch (err) {
    // network error — possibly running a static server. Fallback to client-side demo login.
    console.warn('Auth request failed, falling back to demo mode', err);
    if (isLogin) {
      localStorage.setItem("jwt_token", "demo-token");
      localStorage.setItem("user_role", role);
      localStorage.setItem("username", username);
      showMessage("Offline mode: logged in (demo)", "ok");
      setTimeout(() => (window.location.href = `/templates/${role}.html`), 800);
    } else {
      showMessage("Registration is not available offline.", "err");
    }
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
