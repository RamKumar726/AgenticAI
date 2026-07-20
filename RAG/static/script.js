// --- CONFIGURATION ---
const API_BASE = 'http://127.0.0.1:8000';
let currentCollection = 'hr_policies';

// --- INITIALIZATION ---
document.addEventListener('DOMContentLoaded', () => {
    checkHealth();
    setupChatListeners();
});

function setupChatListeners() {
    const userInput = document.getElementById('userInput');
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendQuery();
        }
    });
    userInput.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = Math.min(this.scrollHeight, 80) + 'px';
    });
    
    // Close modal on Escape
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            document.getElementById('chatModal').classList.remove('active');
        }
    });
}

// --- UI TOGGLES ---
function toggleChat() {
    const modal = document.getElementById('chatModal');
    modal.classList.toggle('active');
    if (modal.classList.contains('active')) {
        document.getElementById('userInput').focus();
    }
}

function openModal(id) {
    document.getElementById(id).classList.add('active');
}

function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

function toggleCustomInput() {
    const val = document.getElementById('modalCollection').value;
    document.getElementById('customCollectionGroup').style.display = val === 'custom' ? 'block' : 'none';
}

// --- API FUNCTIONS ---
async function checkHealth() {
    const statusEl = document.getElementById('healthStatus');
    try {
        await fetch(`${API_BASE}/health`);
        statusEl.className = 'health-indicator health-connected';
        statusEl.innerHTML = '<i class="fas fa-circle"></i> Online';
    } catch (error) {
        statusEl.className = 'health-indicator health-disconnected';
        statusEl.innerHTML = '<i class="fas fa-circle"></i> Offline';
    }
}

async function sendQuery() {
    const input = document.getElementById('userInput');
    const question = input.value.trim();
    if (!question) return;

    addMessage('user', question);
    input.value = '';
    input.style.height = 'auto';

    const thinkingId = addThinkingMessage();

    try {
        const response = await fetch(`${API_BASE}/query`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                question: question,
                collection_name: currentCollection
            })
        });

        if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
        
        const data = await response.json();
        removeThinkingMessage(thinkingId);
        addMessage('bot', marked.parse(data.answer), true);
    } catch (error) {
        removeThinkingMessage(thinkingId);
        addMessage('bot', '❌ Error: Could not connect to backend.');
    }
}

async function ingestPDF(path, collection) {
    showModalStatus('modalIngestStatus', '<i class="fas fa-spinner fa-spin"></i> Ingesting...', 'info');
    try {
        const response = await fetch(`${API_BASE}/ingest`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ file_path: path, collection_name: collection })
        });
        const data = await response.json();
        if (response.ok) {
            showModalStatus('modalIngestStatus', `✓ ${data.message || 'Ingested successfully!'}`, 'success');
            setTimeout(() => closeModal('ingestModal'), 1500);
        } else {
            showModalStatus('modalIngestStatus', `✗ ${data.detail || 'Ingestion failed'}`, 'error');
        }
    } catch {
        showModalStatus('modalIngestStatus', '✗ Connection failed', 'error');
    }
}

async function deleteCollection(collection) {
    if (!confirm(`Are you sure you want to delete the "${collection}" collection?\n\nThis action cannot be undone.`)) return;
    
    showModalStatus('modalDeleteStatus', '<i class="fas fa-spinner fa-spin"></i> Deleting...', 'info');
    try {
        const response = await fetch(`${API_BASE}/ingest`, {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ collection_name: collection })
        });
        const data = await response.json();
        if (response.ok) {
            showModalStatus('modalDeleteStatus', `✓ Collection "${collection}" deleted`, 'success');
            setTimeout(() => closeModal('deleteModal'), 1500);
        } else {
            showModalStatus('modalDeleteStatus', `✗ ${data.detail || 'Deletion failed'}`, 'error');
        }
    } catch {
        showModalStatus('modalDeleteStatus', '✗ Connection failed', 'error');
    }
}

// --- WRAPPER FUNCTIONS ---
function ingestFromModal() {
    const path = document.getElementById('modalFilePath').value;
    let collection = document.getElementById('modalCollection').value;
    if (collection === 'custom') {
        collection = document.getElementById('customCollection').value.trim();
        if (!collection) return showModalStatus('modalIngestStatus', 'Please enter a custom name', 'error');
    }
    if (!path) return showModalStatus('modalIngestStatus', 'Please enter a file path', 'error');
    ingestPDF(path, collection);
}

function deleteFromModal() {
    const collection = document.getElementById('modalDeleteCollection').value;
    deleteCollection(collection);
}

function switchPersona() {
    currentCollection = document.getElementById('chatCollection').value;
    const names = { 'hr_policies': '👔 HR Assistant', 'telecom_support': '📡 Telecom Support' };
    addMessage('bot', `Switched to <strong>${names[currentCollection]}</strong> persona.`, true);
}

// --- CHAT HELPER FUNCTIONS ---
function addMessage(type, content, isHtml = false) {
    const container = document.getElementById('chatMessages');
    const div = document.createElement('div');
    div.className = `message ${type}`;
    const avatar = type === 'user' ? 'user' : 'robot';
    const messageContent = isHtml ? content : escapeHtml(content);
    div.innerHTML = `
        <div class="message-avatar"><i class="fas fa-${avatar}"></i></div>
        <div class="message-content">${messageContent}</div>
    `;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
}

function addThinkingMessage() {
    const container = document.getElementById('chatMessages');
    const div = document.createElement('div');
    const id = 'think-' + Date.now();
    div.id = id;
    div.className = 'message bot';
    div.innerHTML = `
        <div class="message-avatar"><i class="fas fa-robot"></i></div>
        <div class="message-content"><div class="thinking-dots"><span></span><span></span><span></span></div></div>
    `;
    container.appendChild(div);
    container.scrollTop = container.scrollHeight;
    return id;
}

function removeThinkingMessage(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function showModalStatus(id, message, type) {
    const el = document.getElementById(id);
    el.innerHTML = `<div class="status-message status-${type}">${message}</div>`;
    if (type === 'success') {
        setTimeout(() => { el.innerHTML = ''; }, 5000);
    }
}