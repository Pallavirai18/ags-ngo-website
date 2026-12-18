const API_BASE = "http://127.0.0.1:8000";
const loginPanel = document.querySelector("#loginPanel");
const dashboardPanel = document.querySelector("#dashboardPanel");
const loginForm = document.querySelector("#adminLoginForm");
const loginFeedback = document.querySelector("#loginFeedback");
const dashboardFeedback = document.querySelector("#dashboardFeedback");
const messagesBody = document.querySelector("#messagesBody");
const messageCount = document.querySelector("#messageCount");
let adminToken = "";

function showDashboard() {
  loginPanel.classList.add("admin-hidden");
  dashboardPanel.classList.remove("admin-hidden");
}
function showLogin() {
  dashboardPanel.classList.add("admin-hidden");
  loginPanel.classList.remove("admin-hidden");
}
function formatDate(value) {
  if (!value) return "—";
  const date = new Date(value);
  return Number.isNaN(date.getTime()) ? value : date.toLocaleString();
}
function addCell(row, value, className = "") {
  const cell = document.createElement("td");
  if (className) cell.className = className;
  cell.textContent = value || "—";
  row.appendChild(cell);
}
async function loadMessages() {
  dashboardFeedback.textContent = "Loading enquiries…";
  try {
    const response = await fetch(`${API_BASE}/api/admin/messages`, {
      headers: { Authorization: `Bearer ${adminToken}` }
    });
    if (response.status === 401) {
      adminToken = "";
      showLogin();
      loginFeedback.textContent = "Your session expired. Please sign in again.";
      return;
    }
    if (!response.ok) throw new Error("Could not load messages. Please try again.");
    const messages = await response.json();
    messagesBody.replaceChildren();
    messageCount.textContent = `${messages.length} ${messages.length === 1 ? "enquiry" : "enquiries"} received`;
    if (!messages.length) {
      const row = document.createElement("tr");
      const cell = document.createElement("td");
      cell.colSpan = 4;
      cell.textContent = "No enquiries have been received yet.";
      row.appendChild(cell);
      messagesBody.appendChild(row);
    } else {
      for (const item of messages) {
        const row = document.createElement("tr");
        addCell(row, formatDate(item.created_at));
        const contact = document.createElement("td");
        const name = document.createElement("strong");
        name.textContent = item.name;
        const email = document.createElement("div");
        email.textContent = item.email;
        const phone = document.createElement("div");
        phone.textContent = item.phone || "No phone supplied";
        contact.append(name, email, phone);
        row.appendChild(contact);
        addCell(row, item.subject);
        addCell(row, item.message, "message-cell");
        messagesBody.appendChild(row);
      }
    }
    dashboardFeedback.textContent = "";
  } catch (error) {
    dashboardFeedback.textContent = error.message;
  }
}
loginForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  loginFeedback.textContent = "Signing in…";
  const payload = {
    username: document.querySelector("#adminUsername").value.trim(),
    password: document.querySelector("#adminPassword").value
  };
  try {
    const response = await fetch(`${API_BASE}/api/admin/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || "Login failed.");
    adminToken = data.access_token;
    loginForm.reset();
    showDashboard();
    await loadMessages();
  } catch (error) {
    loginFeedback.textContent = error.message.includes("Failed to fetch")
      ? "Cannot reach the backend. Start FastAPI and try again."
      : error.message;
  }
});
document.querySelector("#refreshButton").addEventListener("click", loadMessages);
document.querySelector("#logoutButton").addEventListener("click", () => {
  adminToken = "";
  messagesBody.replaceChildren();
  showLogin();
  loginFeedback.textContent = "You have been logged out.";
});
