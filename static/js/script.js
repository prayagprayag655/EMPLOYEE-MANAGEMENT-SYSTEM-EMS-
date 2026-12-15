/* =============================================================
   EMPLOYEE MANAGEMENT SYSTEM (EMS)
   Shared JavaScript  -  static/js/script.js
   -------------------------------------------------------------
   Small helpers used by every page:
     * sidebar toggle (mobile)
     * toast messages
     * table search / filter
     * a reusable confirm modal
     * real API calls (delete / update) to the Flask backend
     * the dashboard charts (Chart.js)
   ============================================================= */

/* ---------- 1. SIDEBAR TOGGLE (mobile) ---------- */
function toggleSidebar() {
    document.body.classList.toggle('sidebar-open');
}

/* ---------- 2. TOAST MESSAGES ---------- */
function showToast(message, type) {
    type = type || 'success';
    const icons = { success: 'check-circle-fill', danger: 'x-circle-fill', warning: 'exclamation-triangle-fill', info: 'info-circle-fill' };
    const box = document.getElementById('toastBox');
    if (!box) { alert(message); return; }

    const id = 'toast-' + Date.now();
    box.insertAdjacentHTML('beforeend', `
        <div id="${id}" class="toast align-items-center text-bg-${type} border-0" role="alert">
            <div class="d-flex">
                <div class="toast-body"><i class="bi bi-${icons[type] || 'info-circle'} me-2"></i>${message}</div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
            </div>
        </div>`);
    const el = document.getElementById(id);
    const t = new bootstrap.Toast(el, { delay: 3000 });
    t.show();
    el.addEventListener('hidden.bs.toast', () => el.remove());
}

/* ---------- 3. TABLE SEARCH ---------- */
function tableSearch(input, tableId) {
    const q = input.value.toLowerCase().trim();
    const rows = document.querySelectorAll('#' + tableId + ' tbody tr');
    let visible = 0;
    rows.forEach(row => {
        if (row.id && row.id.endsWith('-empty')) return;   // skip the empty-state row
        const match = row.innerText.toLowerCase().includes(q);
        row.style.display = match ? '' : 'none';
        if (match) visible++;
    });
    const empty = document.getElementById(tableId + '-empty');
    if (empty) empty.style.display = visible === 0 ? 'block' : 'none';
}

function globalSearch(value) {
    const table = document.getElementById('mainTable');
    if (table) {
        const q = value.toLowerCase().trim();
        table.querySelectorAll('tbody tr').forEach(row => {
            row.style.display = row.innerText.toLowerCase().includes(q) ? '' : 'none';
        });
    }
}

/* ---------- 4. REUSABLE CONFIRM MODAL ---------- */
function askConfirm(title, message, onConfirm, okText) {
    const id = 'confirmModal';
    const old = document.getElementById(id);
    if (old) old.remove();

    document.body.insertAdjacentHTML('beforeend', `
        <div class="modal fade" id="${id}" tabindex="-1">
          <div class="modal-dialog modal-dialog-centered modal-sm">
            <div class="modal-content border-0 shadow">
              <div class="modal-body text-center p-4">
                <div class="icon bg-soft-danger mx-auto mb-3" style="width:56px;height:56px;border-radius:16px;display:grid;place-items:center;font-size:26px;">
                    <i class="bi bi-exclamation-triangle"></i>
                </div>
                <h5 class="fw-bold">${title}</h5>
                <p class="text-muted small mb-0">${message}</p>
              </div>
              <div class="modal-footer border-0 justify-content-center pt-0">
                <button class="btn btn-light" data-bs-dismiss="modal">Cancel</button>
                <button class="btn btn-danger" id="${id}-ok">${okText || 'Delete'}</button>
              </div>
            </div>
          </div>
        </div>`);

    const modalEl = document.getElementById(id);
    const modal = new bootstrap.Modal(modalEl);
    document.getElementById(id + '-ok').addEventListener('click', () => {
        modal.hide();
        onConfirm();
    });
    modal.show();
}

/* ---------- 5. REAL API CALLS (talk to the Flask backend) ---------- */
async function apiRequest(url, method, payload) {
    const opts = { method: method || 'GET', headers: {} };
    if (payload !== undefined) {
        opts.headers['Content-Type'] = 'application/json';
        opts.body = JSON.stringify(payload);
    }
    try {
        const res = await fetch(url, opts);
        let data = {};
        try { data = await res.json(); } catch (e) { /* non-JSON response */ }
        return { ok: res.ok, data: data };
    } catch (e) {
        return { ok: false, data: { error: 'Network error - is the server running?' } };
    }
}

/* Delete a record after confirmation, then reload the page. */
function deleteRecord(url, name) {
    askConfirm('Delete record?',
        'Are you sure you want to delete <b>' + (name || 'this record') + '</b>? This action cannot be undone.',
        async function () {
            const r = await apiRequest(url, 'DELETE');
            if (r.data && r.data.success) {
                showToast(r.data.message || 'Record deleted.', 'success');
                setTimeout(() => location.reload(), 700);
            } else {
                showToast((r.data && r.data.error) || 'Could not delete the record.', 'danger');
            }
        });
}

/* Send a PUT/POST update, then reload. Used by leave approvals etc. */
async function sendUpdate(url, payload, successMsg, method) {
    const r = await apiRequest(url, method || 'PUT', payload);
    if (r.data && r.data.success) {
        showToast(successMsg || r.data.message || 'Saved.', 'success');
        setTimeout(() => location.reload(), 700);
    } else {
        showToast((r.data && r.data.error) || 'Could not save the change.', 'danger');
    }
    return r;
}

/* ---------- 6. DASHBOARD CHARTS ---------- */
function initDashboardCharts() {
    const dataEl = document.getElementById('chartData');
    if (!dataEl || typeof Chart === 'undefined') return;
    const d = JSON.parse(dataEl.textContent);

    Chart.defaults.font.family = "'Segoe UI', sans-serif";
    Chart.defaults.color = '#64748b';

    const palette = ['#4f46e5', '#06b6d4', '#16a34a', '#f59e0b', '#dc2626', '#8b5cf6', '#0ea5e9', '#ec4899'];

    new Chart(document.getElementById('deptChart'), {
        type: 'doughnut',
        data: {
            labels: d.departments.labels,
            datasets: [{ data: d.departments.values, backgroundColor: palette, borderWidth: 0, hoverOffset: 6 }]
        },
        options: { cutout: '62%', plugins: { legend: { position: 'bottom', labels: { boxWidth: 12, padding: 14 } } } }
    });

    new Chart(document.getElementById('attendanceChart'), {
        type: 'bar',
        data: {
            labels: d.attendance.labels,
            datasets: [
                { label: 'Present', data: d.attendance.present, backgroundColor: '#4f46e5', borderRadius: 6, maxBarThickness: 26 },
                { label: 'Absent', data: d.attendance.absent, backgroundColor: '#f59e0b', borderRadius: 6, maxBarThickness: 26 }
            ]
        },
        options: {
            plugins: { legend: { position: 'top', labels: { boxWidth: 12 } } },
            scales: { y: { beginAtZero: true, grid: { color: '#f1f5f9' } }, x: { grid: { display: false } } }
        }
    });

    new Chart(document.getElementById('statusChart'), {
        type: 'pie',
        data: {
            labels: d.status.labels,
            datasets: [{ data: d.status.values, backgroundColor: ['#16a34a', '#dc2626', '#f59e0b'], borderWidth: 0 }]
        },
        options: { plugins: { legend: { position: 'bottom', labels: { boxWidth: 12, padding: 14 } } } }
    });

    new Chart(document.getElementById('leaveChart'), {
        type: 'bar',
        data: {
            labels: d.leaves.labels,
            datasets: [{ label: 'Requests', data: d.leaves.values, backgroundColor: ['#16a34a', '#f59e0b', '#dc2626'], borderRadius: 6, maxBarThickness: 22 }]
        },
        options: {
            indexAxis: 'y',
            plugins: { legend: { display: false } },
            scales: { x: { beginAtZero: true, grid: { color: '#f1f5f9' } }, y: { grid: { display: false } } }
        }
    });
}

/* ---------- 7. RUN ON PAGE LOAD ---------- */
document.addEventListener('DOMContentLoaded', function () {
    initDashboardCharts();
});
