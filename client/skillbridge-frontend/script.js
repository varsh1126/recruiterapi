const API_BASE = "http://127.0.0.1:8000/api";

// 🔐 Get token from localStorage
const token = localStorage.getItem("token");

if (!token) {
    alert("Please login first!");
    window.location.href = "login.html";
}

// Common headers
const headers = {
    "Content-Type": "application/json",
    "Authorization": "Token " + token
};

// 📊 Load Dashboard Stats
function loadDashboard() {
    fetch(API_BASE + "/dashboard/", { headers })
        .then(res => res.json())
        .then(data => {
            document.querySelector(".cards").innerHTML = `
                <div class="card">
                    <h4>Active Projects</h4>
                    <h2>${data.active_projects}</h2>
                </div>
                <div class="card">
                    <h4>Pending Proposals</h4>
                    <h2>${data.pending_proposals}</h2>
                </div>
                <div class="card">
                    <h4>Total Spent</h4>
                    <h2>$${data.total_spent}</h2>
                </div>
                <div class="card">
                    <h4>Hired Freelancers</h4>
                    <h2>${data.hired_freelancers}</h2>
                </div>
            `;
        });
}

// 📁 Load Jobs
function loadJobs() {
    fetch(API_BASE + "/jobs/", { headers })
        .then(res => res.json())
        .then(data => {
            const jobsContainer = document.querySelector(".panel .job-item")?.parentElement;
            jobsContainer.innerHTML = "";

            data.forEach(job => {
                jobsContainer.innerHTML += `
                    <div class="job-item">
                        <h4>${job.title}</h4>
                        <span class="status">${job.status}</span>
                    </div>
                `;
            });
        });
}

// 💬 Load Messages
function loadMessages() {
    fetch(API_BASE + "/messages/", { headers })
        .then(res => res.json())
        .then(data => {
            const messagePanel = document.querySelectorAll(".panel")[1];
            messagePanel.innerHTML = `
                <div class="panel-header">
                    <h3>Recent Messages</h3>
                </div>
            `;

            data.forEach(msg => {
                messagePanel.innerHTML += `
                    <div class="message-item">
                        <h4>${msg.sender}</h4>
                        <p>${msg.content}</p>
                    </div>
                `;
            });
        });
}

// 🚀 Load everything
loadDashboard();
loadJobs();
loadMessages();
