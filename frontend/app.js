const API_URL = "http://localhost:5000";

async function loadTasks() {
  try {
    const res = await fetch(`${API_URL}/tasks`);
    const tasks = await res.json();
    const list = document.getElementById("task-list");
    list.innerHTML = "";
    if (tasks.length === 0) {
      list.innerHTML = '<p class="empty">Aucune tâche pour l\'instant.</p>';
      return;
    }
    tasks.forEach(task => {
      const li = document.createElement("li");
      li.textContent = task.title;
      list.appendChild(li);
    });
  } catch (err) {
    console.error("Erreur lors du chargement des tâches :", err);
  }
}

async function addTask() {
  const input = document.getElementById("task-input");
  const title = input.value.trim();
  if (!title) return;

  try {
    await fetch(`${API_URL}/tasks`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title }),
    });
    input.value = "";
    loadTasks();
  } catch (err) {
    console.error("Erreur lors de l'ajout de la tâche :", err);
  }
}

document.getElementById("task-input").addEventListener("keydown", (e) => {
  if (e.key === "Enter") addTask();
});

loadTasks();
