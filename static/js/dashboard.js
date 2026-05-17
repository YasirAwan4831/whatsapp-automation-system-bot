/**
 * WhatsApp Automation Dashboard — client-side API integration
 */

const API = {
  stats: () => fetch("/api/stats").then((r) => r.json()),
  logs: (limit = 50) => fetch(`/api/logs?limit=${limit}`).then((r) => r.json()),
  search: (q) => fetch(`/api/logs/search?q=${encodeURIComponent(q)}`).then((r) => r.json()),
  simulate: (body) =>
    fetch("/api/simulate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    }).then((r) => r.json()),
  faq: () => fetch("/api/faq").then((r) => r.json()),
  saveFaq: (entries) =>
    fetch("/api/faq", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ entries }),
    }).then((r) => r.json()),
  autoReplies: () => fetch("/api/auto-replies").then((r) => r.json()),
  saveAuto: (data) =>
    fetch("/api/auto-replies", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    }).then((r) => r.json()),
};

function formatLogItem(row) {
  const time = (row.created_at || "").replace("T", " ").slice(0, 19);
  return `
    <div class="log-item">
      <div class="log-meta">${time} · ${row.sender || "—"} · ${row.intent || "—"} (${row.match_type || "—"})</div>
      <div class="log-user">User: ${escapeHtml(row.user_message || "")}</div>
      <div class="log-bot">Bot: ${escapeHtml(row.bot_reply || "")}</div>
    </div>`;
}

function escapeHtml(text) {
  const d = document.createElement("div");
  d.textContent = text;
  return d.innerHTML;
}

function renderLogs(container, logs) {
  if (!logs || !logs.length) {
    container.innerHTML = "<p class='hint'>No conversations yet. Use the simulator to create logs.</p>";
    return;
  }
  container.innerHTML = logs.map(formatLogItem).join("");
}

function renderLogTable(container, logs) {
  if (!logs || !logs.length) {
    container.innerHTML = "<p class='hint'>No results.</p>";
    return;
  }
  const rows = logs
    .map(
      (r) => `
    <tr>
      <td>${(r.created_at || "").slice(0, 19)}</td>
      <td>${escapeHtml(r.sender || "")}</td>
      <td>${escapeHtml(r.user_message || "")}</td>
      <td>${escapeHtml(r.bot_reply || "")}</td>
      <td>${r.intent || "—"}</td>
    </tr>`
    )
    .join("");
  container.innerHTML = `
    <table class="log-table">
      <thead><tr><th>Time</th><th>Sender</th><th>User</th><th>Bot</th><th>Intent</th></tr></thead>
      <tbody>${rows}</tbody>
    </table>`;
}

async function loadStats() {
  const data = await API.stats();
  const intents = data.by_intent || {};
  const topIntent = Object.entries(intents).sort((a, b) => b[1] - a[1])[0];

  const set = (id, val) => {
    const el = document.getElementById(id);
    if (el) el.textContent = val;
  };

  set("statTotal", data.total_messages ?? 0);
  set("statSenders", data.unique_senders ?? 0);
  set("statIntent", topIntent ? topIntent[0] : "—");
  set("aTotal", data.total_messages ?? 0);
  set("aSenders", data.unique_senders ?? 0);

  const chart = document.getElementById("intentChart");
  if (chart) {
    const max = Math.max(...Object.values(intents), 1);
    chart.innerHTML = Object.entries(intents)
      .map(
        ([name, count]) => `
      <div class="intent-bar">
        <span>${name}</span>
        <div class="bar"><div class="fill" style="width:${(count / max) * 100}%"></div></div>
        <span>${count}</span>
      </div>`
      )
      .join("") || "<p class='hint'>No intent data yet.</p>";
  }
}

async function initDashboard() {
  await loadStats();
  const recent = document.getElementById("recentLogs");
  if (recent) {
    const { logs } = await API.logs(15);
    renderLogs(recent, logs);
  }

  const form = document.getElementById("simulateForm");
  if (form) {
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const sender = document.getElementById("simSender").value;
      const message = document.getElementById("simMessage").value;
      const result = await API.simulate({ sender, message });
      document.getElementById("simResult").textContent = JSON.stringify(result, null, 2);
      await loadStats();
      const { logs } = await API.logs(15);
      renderLogs(document.getElementById("recentLogs"), logs);
    });
  }
}

async function initLogs() {
  const container = document.getElementById("fullLogs");
  const refresh = async () => {
    const { logs } = await API.logs(100);
    renderLogTable(container, logs);
  };
  document.getElementById("logRefreshBtn")?.addEventListener("click", refresh);
  document.getElementById("logSearchBtn")?.addEventListener("click", async () => {
    const q = document.getElementById("logSearch").value;
    const { logs } = q ? await API.search(q) : await API.logs(100);
    renderLogTable(container, logs);
  });
  await refresh();
}

async function initSettings() {
  const faqEditor = document.getElementById("faqEditor");
  const autoEditor = document.getElementById("autoEditor");
  const { entries } = await API.faq();
  faqEditor.value = JSON.stringify({ entries }, null, 2);

  const autoData = await API.autoReplies();
  autoEditor.value = JSON.stringify(autoData.data || autoData, null, 2);

  document.getElementById("saveFaqBtn")?.addEventListener("click", async () => {
    try {
      const parsed = JSON.parse(faqEditor.value);
      const res = await API.saveFaq(parsed.entries || parsed);
      document.getElementById("faqStatus").textContent = res.success ? "Saved!" : "Failed";
    } catch {
      document.getElementById("faqStatus").textContent = "Invalid JSON";
    }
  });

  document.getElementById("saveAutoBtn")?.addEventListener("click", async () => {
    try {
      const parsed = JSON.parse(autoEditor.value);
      const res = await API.saveAuto(parsed);
      document.getElementById("autoStatus").textContent = res.success ? "Saved!" : "Failed";
    } catch {
      document.getElementById("autoStatus").textContent = "Invalid JSON";
    }
  });
}

document.addEventListener("DOMContentLoaded", () => {
  const page = document.body.dataset.page;
  if (page === "dashboard" || page === "analytics") loadStats();
  if (page === "dashboard") initDashboard();
  if (page === "logs") initLogs();
  if (page === "settings") initSettings();
});
