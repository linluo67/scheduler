const API_URL = "/api";   

let refreshInterval = null;   

async function fetchTasks() {
    const response = await fetch(`${API_URL}/tasks`);   
    return response.json();   
}
async function fetchStats() {
    const response = await fetch(`${API_URL}/stats`);   
    return response.json();   
}
async function createTask(name, priority) {
    const response = await fetch(`${API_URL}/tasks`, {   
        method: "POST",   
        headers: { "Content-Type": "application/json" },   
        body: JSON.stringify({ name, priority }),   
    });
    return response.json();   
}
async function cancelTask(taskId) {
    const response = await fetch(`${API_URL}/tasks/${taskId}/cancel`, {   
        method: "POST",   
    });
    return response.ok;   
}

function renderTasks(tasks) {
    const container = document.getElementById("tasks");   
    container.innerHTML = "";   
    tasks.forEach(task => {   
        const div = document.createElement("div");   
        div.className = `task-card status-${task.status}`;   
        div.innerHTML = `   
            <h3>${task.name}</h3>   
            <p>Status: ${task.status}</p>   
            <p>Duration: ${task.duration || "N/A"}s</p>   
        `;
        container.appendChild(div);   
    });
}

function renderStats(stats) {
    document.getElementById("total").textContent = stats.total;   
    document.getElementById("pending").textContent = stats.pending;   
    document.getElementById("running").textContent = stats.running;   
    document.getElementById("completed").textContent = stats.completed;   
    document.getElementById("failed").textContent = stats.failed;   
}

async function refresh() {
    const tasks = await fetchTasks();   
    const stats = await fetchStats();   
    renderTasks(tasks);   
    renderStats(stats);   
}

function startAutoRefresh(interval = 5000) {
    refresh();   
    refreshInterval = setInterval(refresh, interval);   
}

function stopAutoRefresh() {
    if (refreshInterval) {   
        clearInterval(refreshInterval);   
        refreshInterval = null;   
    }
}

document.addEventListener("DOMContentLoaded", () => {
    startAutoRefresh();   
});
