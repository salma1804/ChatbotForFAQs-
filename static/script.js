// ============================================================
// script.js — Frontend logic for the FAQ chatbot
//
// What this file does:
//   1. Load FAQ suggestions into the sidebar
//   2. Handle user sending messages (button click or Enter key)
//   3. Call the Flask /chat API endpoint
//   4. Display bot responses with a typing animation
// ============================================================

const messagesEl = document.getElementById('messages');
const userInput  = document.getElementById('userInput');
const sendBtn    = document.getElementById('sendBtn');
const clearChat  = document.getElementById('clearChat');
const suggestedList = document.getElementById('suggestedList');

// ============================================================
// On page load: show welcome message + load FAQ suggestions
// ============================================================
window.addEventListener('DOMContentLoaded', () => {
  showWelcome();
  loadSuggestions();
});

function showWelcome() {
  messagesEl.innerHTML = `
    <div class="welcome">
      <div class="welcome-icon">🤖</div>
      <h2>Hi! I'm the CodeAlpha FAQ Bot</h2>
      <p>Ask me anything about the internship program, tasks, certificates, or how to apply.</p>
    </div>
  `;
}

// ============================================================
// Load suggested questions from the /faqs API endpoint
// and render them as clickable buttons in the sidebar
// ============================================================
async function loadSuggestions() {
  try {
    const res  = await fetch('/faqs');
    const data = await res.json();

    suggestedList.innerHTML = '';

    // Show only first 8 questions to keep sidebar tidy
    data.questions.slice(0, 8).forEach(q => {
      const btn = document.createElement('button');
      btn.className = 'suggested-btn';
      btn.textContent = q;
      btn.addEventListener('click', () => {
        userInput.value = q;
        sendMessage();
      });
      suggestedList.appendChild(btn);
    });

  } catch (err) {
    suggestedList.innerHTML = '<p style="color:var(--text-dim);font-size:0.78rem;padding:8px">Could not load suggestions.</p>';
  }
}

// ============================================================
// Send message — main function
// ============================================================
async function sendMessage() {
  const text = userInput.value.trim();
  if (!text) return;

  // Remove welcome screen on first message
  const welcome = messagesEl.querySelector('.welcome');
  if (welcome) welcome.remove();

  // Render the user's message
  appendMessage('user', text);

  // Clear and reset the textarea
  userInput.value = '';
  autoResize();

  // Disable input while waiting
  setInputEnabled(false);

  // Show a "bot is typing" animation
  const typingId = showTyping();

  try {
    // ── Call the Flask /chat API ──────────────────────────
    // We POST the user's message as JSON.
    // Flask runs it through the NLP engine and returns
    // the best matching answer.
    const response = await fetch('/chat', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify({ message: text }),
    });

    const data = await response.json();

    // Remove typing animation
    removeTyping(typingId);

    // Show the bot's answer
    appendMessage('bot', data.answer, {
      matchedFaq: data.matched_faq,
      score:      data.score,
      matched:    data.matched,
    });

  } catch (err) {
    removeTyping(typingId);
    appendMessage('bot', '⚠️ Connection error. Make sure the Flask server is running.');
  } finally {
    setInputEnabled(true);
    userInput.focus();
  }
}

// ============================================================
// Render a message bubble into the chat window
// ============================================================
function appendMessage(role, text, meta = {}) {
  const msg = document.createElement('div');
  msg.className = `message ${role}`;

  const icon = role === 'bot' ? '🤖' : '🧑';

  // Build meta line (shows which FAQ was matched + score)
  let metaHTML = '';
  if (role === 'bot') {
    if (meta.matched && meta.matchedFaq) {
      metaHTML = `<span class="msg-meta matched">✦ matched: "${shortText(meta.matchedFaq, 45)}" — ${(meta.score * 100).toFixed(0)}% confidence</span>`;
    } else if (meta.matched === false) {
      metaHTML = `<span class="msg-meta">⚠ low confidence — try rephrasing</span>`;
    }
  }

  msg.innerHTML = `
    <div class="msg-icon">${icon}</div>
    <div class="msg-body">
      <div class="msg-bubble">${escapeHTML(text)}</div>
      ${metaHTML}
    </div>
  `;

  messagesEl.appendChild(msg);
  scrollToBottom();
}

// ============================================================
// Typing indicator
// ============================================================
function showTyping() {
  const id  = 'typing-' + Date.now();
  const msg = document.createElement('div');
  msg.className = 'message bot';
  msg.id = id;
  msg.innerHTML = `
    <div class="msg-icon">🤖</div>
    <div class="msg-body">
      <div class="msg-bubble">
        <div class="typing-bubble">
          <span></span><span></span><span></span>
        </div>
      </div>
    </div>
  `;
  messagesEl.appendChild(msg);
  scrollToBottom();
  return id;
}

function removeTyping(id) {
  const el = document.getElementById(id);
  if (el) el.remove();
}

// ============================================================
// Event listeners
// ============================================================

// Send on button click
sendBtn.addEventListener('click', sendMessage);

// Send on Enter (Shift+Enter = new line)
userInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    sendMessage();
  }
});

// Auto-grow textarea as user types
userInput.addEventListener('input', autoResize);

function autoResize() {
  userInput.style.height = 'auto';
  userInput.style.height = Math.min(userInput.scrollHeight, 120) + 'px';
}

// Clear chat button
clearChat.addEventListener('click', () => {
  messagesEl.innerHTML = '';
  showWelcome();
  userInput.focus();
});

// ============================================================
// Helper utilities
// ============================================================

function setInputEnabled(enabled) {
  userInput.disabled = !enabled;
  sendBtn.disabled   = !enabled;
}

function scrollToBottom() {
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

function escapeHTML(str) {
  return str
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function shortText(str, maxLen) {
  return str.length > maxLen ? str.slice(0, maxLen) + '…' : str;
}