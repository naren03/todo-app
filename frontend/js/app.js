/* ─── App State ──────────────────────────────────────────────────── */
const api = new ApiClient("http://localhost:8000");

const state = {
  todos: [],
  filterStatus: null,
  filterPriority: null,
  editingId: null,
};

/* ─── DOM refs ───────────────────────────────────────────────────── */
const dom = {
  // Stats
  statTotal: () => document.getElementById("stat-total"),
  statPending: () => document.getElementById("stat-pending"),
  statProgress: () => document.getElementById("stat-progress"),
  statCompleted: () => document.getElementById("stat-completed"),
  statHighPri: () => document.getElementById("stat-high"),
  statOverdue: () => document.getElementById("stat-overdue"),

  // Create form
  createForm: () => document.getElementById("create-form"),
  newTitle: () => document.getElementById("new-title"),
  newDesc: () => document.getElementById("new-desc"),
  newPriority: () => document.getElementById("new-priority"),
  newStatus: () => document.getElementById("new-status"),
  newDue: () => document.getElementById("new-due"),

  // Filters
  filterStatus: () => document.getElementById("filter-status"),
  filterPriority: () => document.getElementById("filter-priority"),

  // List
  todoList: () => document.getElementById("todo-list"),

  // Edit modal
  editModal: () => document.getElementById("edit-modal"),
  editForm: () => document.getElementById("edit-form"),
  editTitle: () => document.getElementById("edit-title"),
  editDesc: () => document.getElementById("edit-desc"),
  editPriority: () => document.getElementById("edit-priority"),
  editStatus: () => document.getElementById("edit-status"),
  editDue: () => document.getElementById("edit-due"),

  // Toast container
  toastContainer: () => document.getElementById("toast-container"),
};

/* ─── Toast ──────────────────────────────────────────────────────── */
function showToast(message, type = "info") {
  const toast = document.createElement("div");
  toast.className = `toast ${type}`;
  toast.textContent = message;
  dom.toastContainer().appendChild(toast);
  setTimeout(() => toast.remove(), 3000);
}

/* ─── Helpers ────────────────────────────────────────────────────── */
function formatDate(isoStr) {
  if (!isoStr) return null;
  const [y, m, d] = isoStr.split("-");
  return `${d}/${m}/${y}`;
}

function isOverdue(dueDateStr) {
  if (!dueDateStr) return false;
  return new Date(dueDateStr) < new Date(new Date().toDateString());
}

function priorityLabel(p) {
  return { low: "Low", medium: "Medium", high: "High" }[p] ?? p;
}

function statusLabel(s) {
  return (
    { pending: "Pending", in_progress: "In Progress", completed: "Completed" }[
      s
    ] ?? s
  );
}

/* ─── Render Stats ───────────────────────────────────────────────── */
async function loadStats() {
  try {
    const stats = await api.getStats();
    dom.statTotal().textContent = stats.total;
    dom.statPending().textContent = stats.pending;
    dom.statProgress().textContent = stats.in_progress;
    dom.statCompleted().textContent = stats.completed;
    dom.statHighPri().textContent = stats.high_priority;
    dom.statOverdue().textContent = stats.overdue;
  } catch (e) {
    // Stats are non-critical — silently ignore
  }
}

/* ─── Render Todos ───────────────────────────────────────────────── */
function renderTodoItem(todo) {
  const isCompleted = todo.status === "completed";
  const overdue = isOverdue(todo.due_date) && !isCompleted;

  const item = document.createElement("div");
  item.className = [
    "todo-item",
    `priority-${todo.priority}`,
    isCompleted ? "completed" : "",
  ]
    .filter(Boolean)
    .join(" ");
  item.dataset.id = todo.id;

  item.innerHTML = `
    <div class="todo-check ${isCompleted ? "checked" : ""}"
         title="${isCompleted ? "Mark pending" : "Mark complete"}"
         data-action="toggle" data-id="${todo.id}"></div>

    <div class="todo-body">
      <div class="todo-title">${escHtml(todo.title)}</div>
      ${todo.description ? `<div class="todo-desc">${escHtml(todo.description)}</div>` : ""}
      <div class="todo-meta">
        <span class="badge badge-priority-${todo.priority}">${priorityLabel(todo.priority)}</span>
        <span class="badge badge-status-${todo.status}">${statusLabel(todo.status)}</span>
        ${
          todo.due_date
            ? `<span class="todo-due ${overdue ? "overdue" : ""}">
                 ${overdue ? "⚠ " : ""}Due ${formatDate(todo.due_date)}
               </span>`
            : ""
        }
      </div>
    </div>

    <div class="todo-actions">
      <button class="btn btn-ghost btn-sm" data-action="edit" data-id="${todo.id}" title="Edit">✏️</button>
      <button class="btn btn-danger btn-sm" data-action="delete" data-id="${todo.id}" title="Delete">🗑</button>
    </div>
  `;

  return item;
}

function renderTodos() {
  const list = dom.todoList();
  list.innerHTML = "";

  if (state.todos.length === 0) {
    list.innerHTML = `
      <div class="empty-state">
        <div class="empty-icon">📋</div>
        <p>No todos found. Create one above!</p>
      </div>`;
    return;
  }

  state.todos.forEach((todo) => list.appendChild(renderTodoItem(todo)));
}

/* ─── Sanitise output to prevent XSS ────────────────────────────── */
function escHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

/* ─── Load / Refresh ─────────────────────────────────────────────── */
async function refresh() {
  try {
    state.todos = await api.listTodos({
      filterStatus: state.filterStatus,
      filterPriority: state.filterPriority,
    });
    renderTodos();
    loadStats();
  } catch (e) {
    showToast("Failed to load todos: " + e.message, "error");
  }
}

/* ─── Create Todo ────────────────────────────────────────────────── */
async function handleCreate(e) {
  e.preventDefault();
  const title = dom.newTitle().value.trim();
  if (!title) {
    showToast("Title is required.", "error");
    return;
  }

  const payload = {
    title,
    description: dom.newDesc().value.trim() || null,
    priority: dom.newPriority().value,
    status: dom.newStatus().value,
    due_date: dom.newDue().value || null,
  };

  try {
    await api.createTodo(payload);
    dom.createForm().reset();
    showToast("Todo created!", "success");
    await refresh();
  } catch (e) {
    showToast("Error: " + e.message, "error");
  }
}

/* ─── Toggle complete ────────────────────────────────────────────── */
async function handleToggle(id) {
  const todo = state.todos.find((t) => t.id === Number(id));
  if (!todo) return;
  const newStatus = todo.status === "completed" ? "pending" : "completed";
  try {
    await api.updateStatus(todo.id, newStatus);
    await refresh();
  } catch (e) {
    showToast("Error: " + e.message, "error");
  }
}

/* ─── Delete ─────────────────────────────────────────────────────── */
async function handleDelete(id) {
  if (!confirm("Delete this todo?")) return;
  try {
    await api.deleteTodo(id);
    showToast("Todo deleted.", "success");
    await refresh();
  } catch (e) {
    showToast("Error: " + e.message, "error");
  }
}

/* ─── Edit modal ─────────────────────────────────────────────────── */
function openEditModal(id) {
  const todo = state.todos.find((t) => t.id === Number(id));
  if (!todo) return;
  state.editingId = todo.id;

  dom.editTitle().value = todo.title;
  dom.editDesc().value = todo.description || "";
  dom.editPriority().value = todo.priority;
  dom.editStatus().value = todo.status;
  dom.editDue().value = todo.due_date || "";

  dom.editModal().classList.add("active");
}

function closeEditModal() {
  dom.editModal().classList.remove("active");
  state.editingId = null;
}

async function handleEditSave(e) {
  e.preventDefault();
  if (!state.editingId) return;

  const payload = {
    title: dom.editTitle().value.trim(),
    description: dom.editDesc().value.trim() || null,
    priority: dom.editPriority().value,
    status: dom.editStatus().value,
    due_date: dom.editDue().value || null,
  };

  try {
    await api.updateTodo(state.editingId, payload);
    closeEditModal();
    showToast("Todo updated!", "success");
    await refresh();
  } catch (e) {
    showToast("Error: " + e.message, "error");
  }
}

/* ─── Filters ────────────────────────────────────────────────────── */
function handleFilters() {
  state.filterStatus = dom.filterStatus().value || null;
  state.filterPriority = dom.filterPriority().value || null;
  refresh();
}

/* ─── Event delegation on todo list ─────────────────────────────── */
function handleListClick(e) {
  const btn = e.target.closest("[data-action]");
  if (!btn) return;
  const { action, id } = btn.dataset;
  if (action === "toggle") handleToggle(id);
  if (action === "edit") openEditModal(id);
  if (action === "delete") handleDelete(id);
}

/* ─── Boot ───────────────────────────────────────────────────────── */
document.addEventListener("DOMContentLoaded", () => {
  dom.createForm().addEventListener("submit", handleCreate);
  dom.todoList().addEventListener("click", handleListClick);
  dom.editForm().addEventListener("submit", handleEditSave);
  dom.filterStatus().addEventListener("change", handleFilters);
  dom.filterPriority().addEventListener("change", handleFilters);

  // Close modal on overlay click
  dom.editModal().addEventListener("click", (e) => {
    if (e.target === dom.editModal()) closeEditModal();
  });

  document
    .getElementById("btn-modal-close")
    .addEventListener("click", closeEditModal);
  document
    .getElementById("btn-edit-cancel")
    .addEventListener("click", closeEditModal);

  refresh();
});
