/**
 * ApiClient — centralised HTTP client for the Todo REST API.
 * All methods return plain JS objects (parsed JSON) or throw on error.
 */
class ApiClient {
  constructor(baseUrl = "http://localhost:8000") {
    this.baseUrl = baseUrl.replace(/\/$/, "");
  }

  async _request(method, path, body = null) {
    const url = `${this.baseUrl}${path}`;
    const options = {
      method,
      headers: { "Content-Type": "application/json" },
    };
    if (body !== null) {
      options.body = JSON.stringify(body);
    }

    const res = await fetch(url, options);

    if (res.status === 204) return null; // No Content

    const data = await res.json().catch(() => null);

    if (!res.ok) {
      const message = Array.isArray(data?.detail)
        ? data.detail.map((d) => d.msg).join(", ")
        : data?.detail || `HTTP ${res.status}`;
      throw new Error(message);
    }

    return data;
  }

  // ── Stats ─────────────────────────────────────────────────────────
  getStats() {
    return this._request("GET", "/api/todos/stats");
  }

  // ── Todos ─────────────────────────────────────────────────────────
  listTodos({ filterStatus = null, filterPriority = null } = {}) {
    const params = new URLSearchParams();
    if (filterStatus) params.set("filter_status", filterStatus);
    if (filterPriority) params.set("filter_priority", filterPriority);
    const qs = params.toString() ? `?${params}` : "";
    return this._request("GET", `/api/todos${qs}`);
  }

  getTodo(id) {
    return this._request("GET", `/api/todos/${id}`);
  }

  createTodo(payload) {
    return this._request("POST", "/api/todos", payload);
  }

  updateTodo(id, payload) {
    return this._request("PUT", `/api/todos/${id}`, payload);
  }

  updateStatus(id, newStatus) {
    return this._request("PATCH", `/api/todos/${id}/status`, {
      status: newStatus,
    });
  }

  deleteTodo(id) {
    return this._request("DELETE", `/api/todos/${id}`);
  }
}

// Export for use by app.js (loaded as classic script, so attach to window)
window.ApiClient = ApiClient;
