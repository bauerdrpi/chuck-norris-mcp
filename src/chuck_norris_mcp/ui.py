"""HTML UI for the Chuck Norris MCP server."""

HTML = """\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Chuck Norris MCP</title>
<style>
  :root {
    --bg: #0c0c0c;
    --surface: #161616;
    --surface2: #1e1e1e;
    --surface3: #282828;
    --border: #333;
    --accent: #ff4d4d;
    --accent-soft: #ff4d4d22;
    --accent-hover: #ff6666;
    --blue: #4d9fff;
    --green: #34d399;
    --gold: #fbbf24;
    --purple: #a78bfa;
    --text: #f0f0f0;
    --text2: #a0a0a0;
    --text3: #666;
    --radius: 12px;
    --radius-sm: 8px;
    --shadow: 0 2px 12px rgba(0,0,0,0.3);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, system-ui, sans-serif;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    line-height: 1.5;
  }

  /* Header */
  header {
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 1.2rem 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .logo { display: flex; align-items: center; gap: 0.8rem; }
  .logo-icon { font-size: 1.8rem; }
  .logo h1 { font-size: 1.3rem; font-weight: 700; letter-spacing: -0.02em; }
  .logo h1 span { color: var(--accent); }
  .status-pill {
    display: flex; align-items: center; gap: 6px;
    background: var(--surface2); border: 1px solid var(--border);
    padding: 0.35rem 0.8rem; border-radius: 20px; font-size: 0.78rem; color: var(--text2);
  }
  .status-pill .dot { width: 6px; height: 6px; border-radius: 50%; }
  .dot.on { background: var(--green); box-shadow: 0 0 6px var(--green); }
  .dot.off { background: var(--accent); }

  main { max-width: 960px; margin: 0 auto; padding: 1.5rem 1rem; }

  /* Tabs */
  .tabs {
    display: flex; gap: 4px; margin-bottom: 1.5rem;
    background: var(--surface); border: 1px solid var(--border);
    border-radius: var(--radius); padding: 4px; overflow-x: auto;
  }
  .tab {
    flex: 1; text-align: center;
    background: transparent; border: none; color: var(--text2);
    padding: 0.55rem 0.8rem; border-radius: var(--radius-sm);
    cursor: pointer; font-size: 0.85rem; font-weight: 500;
    transition: all 0.15s; white-space: nowrap;
  }
  .tab:hover { color: var(--text); background: var(--surface2); }
  .tab.active { background: var(--accent); color: #fff; font-weight: 600; }

  .panel { display: none; }
  .panel.active { display: block; }

  /* Cards */
  .card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow);
  }
  .card h3 {
    font-size: 1rem; font-weight: 600; margin-bottom: 1rem;
    display: flex; align-items: center; gap: 0.5rem;
  }
  .card h3 .icon { font-size: 1.1rem; }

  /* Forms */
  label { display: block; color: var(--text2); font-size: 0.8rem; font-weight: 500; margin-bottom: 0.3rem; text-transform: uppercase; letter-spacing: 0.04em; }
  input, select {
    width: 100%; padding: 0.55rem 0.75rem;
    background: var(--surface2); border: 1px solid var(--border);
    color: var(--text); border-radius: var(--radius-sm);
    font-size: 0.9rem; margin-bottom: 0.75rem;
    transition: border-color 0.15s;
  }
  input:focus, select:focus { outline: none; border-color: var(--accent); }
  input::placeholder { color: var(--text3); }
  .row { display: flex; gap: 0.75rem; }
  .row > * { flex: 1; }

  /* Buttons */
  button, .btn {
    background: var(--accent); color: #fff; border: none;
    padding: 0.55rem 1.2rem; border-radius: var(--radius-sm);
    cursor: pointer; font-size: 0.85rem; font-weight: 600;
    transition: all 0.15s; display: inline-flex; align-items: center; gap: 0.4rem;
  }
  button:hover { background: var(--accent-hover); transform: translateY(-1px); }
  button:active { transform: translateY(0); }
  button:disabled { opacity: 0.4; cursor: not-allowed; transform: none; }
  .btn-ghost {
    background: transparent; border: 1px solid var(--border); color: var(--text2);
  }
  .btn-ghost:hover { border-color: var(--accent); color: var(--text); background: var(--accent-soft); }

  /* Results */
  .result {
    background: var(--surface2); border: 1px solid var(--border);
    border-radius: var(--radius-sm); padding: 1rem; margin-top: 0.75rem;
    min-height: 50px; font-size: 0.9rem; line-height: 1.7;
    white-space: pre-wrap; word-break: break-word;
  }
  .result.error { border-color: var(--accent); color: var(--accent); }
  .result .joke { font-size: 1.05rem; color: var(--gold); font-weight: 500; }
  .lbl { color: var(--text3); font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.2rem; }

  /* Chat mini */
  .mini-chat { margin-top: 0.75rem; border-top: 1px solid var(--border); padding-top: 0.75rem; }
  .mini-chat-messages {
    max-height: 250px; overflow-y: auto; margin-bottom: 0.5rem;
    display: flex; flex-direction: column; gap: 0.5rem;
  }
  .mini-msg { padding: 0.6rem 0.8rem; border-radius: var(--radius-sm); font-size: 0.88rem; line-height: 1.6; max-width: 90%; }
  .mini-msg.user { background: var(--surface3); align-self: flex-end; color: var(--text2); }
  .mini-msg.ai { background: var(--accent-soft); border: 1px solid var(--accent); align-self: flex-start; }
  .mini-input-row { display: flex; gap: 0.4rem; }
  .mini-input-row input { margin-bottom: 0; }

  /* Battle Chat */
  .chat-container { display: flex; flex-direction: column; height: 480px; }
  .chat-messages {
    flex: 1; overflow-y: auto; padding: 1rem;
    background: var(--bg); border: 1px solid var(--border);
    border-radius: var(--radius-sm); margin-bottom: 0.75rem;
    display: flex; flex-direction: column; gap: 0.6rem;
  }
  .chat-msg { padding: 0.7rem 1rem; border-radius: var(--radius-sm); max-width: 85%; line-height: 1.6; font-size: 0.9rem; }
  .chat-msg.user { background: var(--surface3); align-self: flex-end; }
  .chat-msg.chuck { background: var(--accent-soft); border: 1px solid var(--accent); align-self: flex-start; }
  .chat-msg .msg-author { font-size: 0.7rem; color: var(--text3); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.25rem; }
  .chat-msg.chuck .msg-author { color: var(--accent); }
  .chat-input-row { display: flex; gap: 0.4rem; }
  .chat-input-row input { flex: 1; margin-bottom: 0; }
  .chat-status { text-align: center; color: var(--text3); font-size: 0.8rem; padding: 0.4rem; }

  /* Film entries */
  .film-entry { padding: 0.6rem 0; border-bottom: 1px solid var(--border); }
  .film-entry:last-child { border-bottom: none; }
  .film-title { color: var(--gold); font-weight: 600; }
  .film-meta { color: var(--text2); font-size: 0.82rem; }
  .film-fact { color: var(--green); font-size: 0.82rem; margin-top: 0.15rem; }

  /* Art cards */
  .art-card { padding: 0.6rem 0; border-bottom: 1px solid var(--border); }
  .art-card:last-child { border-bottom: none; }
  .art-name { color: var(--gold); font-weight: 600; }
  .art-origin { color: var(--text2); font-size: 0.82rem; }
  .art-rank { color: var(--green); font-size: 0.82rem; margin-top: 0.15rem; }

  /* Episode */
  .ep-title { color: var(--gold); font-size: 1.05rem; font-weight: 600; }
  .ep-meta { color: var(--text2); font-size: 0.82rem; margin-bottom: 0.4rem; }

  /* Categories */
  .categories { display: flex; flex-wrap: wrap; gap: 0.35rem; }
  .cat-tag {
    background: var(--surface3); padding: 0.3rem 0.65rem; border-radius: 20px;
    font-size: 0.78rem; color: var(--green); cursor: pointer;
    border: 1px solid transparent; transition: all 0.15s;
  }
  .cat-tag:hover { border-color: var(--green); background: var(--surface2); }

  .highlight-list { padding-left: 1.2rem; }
  .highlight-list li { margin-bottom: 0.35rem; color: var(--text); font-size: 0.9rem; }
  .highlight-list li::marker { color: var(--accent); }

  .spinner { display: inline-block; width: 14px; height: 14px; border: 2px solid var(--border); border-top-color: var(--accent); border-radius: 50%; animation: spin 0.5s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }

  .divider { border: none; border-top: 1px solid var(--border); margin: 1rem 0; }

  @media (max-width: 640px) {
    .row { flex-direction: column; gap: 0; }
    header { flex-direction: column; gap: 0.5rem; text-align: center; }
    .tabs { overflow-x: auto; }
  }
</style>
</head>
<body>

<header>
  <div class="logo">
    <span class="logo-icon">&#x1f94b;</span>
    <h1><span>Chuck Norris</span> MCP</h1>
  </div>
  <div class="status-pill"><span class="dot" id="statusDot"></span><span id="statusText">Connecting...</span></div>
</header>

<main>
  <div class="tabs">
    <div class="tab active" data-tab="jokes">Jokes</div>
    <div class="tab" data-tab="martial">Martial Arts</div>
    <div class="tab" data-tab="battlechat">Battle</div>
    <div class="tab" data-tab="acting">Career</div>
    <div class="tab" data-tab="walker">Walker</div>
  </div>

  <!-- JOKES -->
  <div class="panel active" id="jokes">
    <div class="card">
      <h3><span class="icon">&#x1f602;</span> Random Joke</h3>
      <div class="row">
        <div><label>Category (optional)</label><input id="jokeCategory" placeholder="dev, science, animal..."></div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="getRandomJoke()">Get Joke</button></div>
      </div>
      <div class="result" id="randomJokeResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f50d;</span> Search Jokes</h3>
      <div class="row">
        <div><label>Query</label><input id="searchQuery" placeholder="roundhouse, computer, infinity..."></div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="searchJokes()">Search</button></div>
      </div>
      <div class="result" id="searchResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f3f7;</span> Categories</h3>
      <button onclick="listCategories()">Load Categories</button>
      <div class="result" id="categoriesResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x2728;</span> AI Joke Generator</h3>
      <p style="color:var(--text2);font-size:0.85rem;margin-bottom:0.75rem">Ask the AI to generate a custom Chuck Norris joke about any topic.</p>
      <div class="mini-chat" id="jokeChatArea">
        <div class="mini-chat-messages" id="jokeChatMsgs"></div>
        <div class="mini-input-row">
          <input id="jokeChatInput" placeholder="Generate a joke about programming..." onkeydown="if(event.key==='Enter')sendMiniChat('jokes','jokeChatInput','jokeChatMsgs')">
          <button onclick="sendMiniChat('jokes','jokeChatInput','jokeChatMsgs')">Generate</button>
        </div>
      </div>
    </div>
  </div>

  <!-- MARTIAL ARTS -->
  <div class="panel" id="martial">
    <div class="card">
      <h3><span class="icon">&#x1f94b;</span> Martial Arts Info</h3>
      <div class="row">
        <div><label>Name (blank = list all)</label><input id="artName" placeholder="karate, brazilian jiu-jitsu..."></div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="getMartialArts()">Look Up</button></div>
      </div>
      <div class="result" id="martialResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f4ac;</span> Ask Chuck About Martial Arts</h3>
      <p style="color:var(--text2);font-size:0.85rem;margin-bottom:0.75rem">Chat with Chuck about techniques, training, or any martial art.</p>
      <div class="mini-chat">
        <div class="mini-chat-messages" id="martialChatMsgs"></div>
        <div class="mini-input-row">
          <input id="martialChatInput" placeholder="What's the best kick for self-defense?" onkeydown="if(event.key==='Enter')sendMiniChat('martial_arts','martialChatInput','martialChatMsgs')">
          <button onclick="sendMiniChat('martial_arts','martialChatInput','martialChatMsgs')">Ask Chuck</button>
        </div>
      </div>
    </div>
  </div>

  <!-- BATTLE CHAT -->
  <div class="panel" id="battlechat">
    <div class="card">
      <h3><span class="icon">&#x1f4a5;</span> Battle Chuck Norris</h3>
      <p style="color:var(--text2);margin-bottom:1rem;font-size:0.85rem">Enter the ring and fight Chuck Norris in real-time. He responds to your every move. You will lose.</p>
      <div id="chatSetup">
        <div class="row">
          <div><label>Your Fighter Name</label><input id="chatChallenger" placeholder="Batman, The Rock..."></div>
          <div>
            <label>Chuck's Martial Art</label>
            <select id="chatArt">
              <option value="Tang Soo Do">Tang Soo Do</option>
              <option value="Brazilian Jiu-Jitsu">Brazilian Jiu-Jitsu</option>
              <option value="Chun Kuk Do">Chun Kuk Do</option>
              <option value="Taekwondo">Taekwondo</option>
              <option value="Karate" selected>Karate</option>
              <option value="Judo">Judo</option>
            </select>
          </div>
        </div>
        <button onclick="startBattleChat()">Enter the Ring</button>
      </div>
      <div class="chat-container" id="chatContainer" style="display:none">
        <div class="chat-messages" id="chatMessages"></div>
        <div class="chat-input-row">
          <input id="chatInput" placeholder="Describe your attack..." onkeydown="if(event.key==='Enter')sendChatMsg()">
          <button id="chatSendBtn" onclick="sendChatMsg()">Attack!</button>
          <button class="btn-ghost" onclick="surrenderBattle()">Surrender</button>
        </div>
      </div>
    </div>
  </div>

  <!-- ACTING -->
  <div class="panel" id="acting">
    <div class="card">
      <h3><span class="icon">&#x1f3ac;</span> Filmography</h3>
      <div class="row">
        <div>
          <label>Decade</label>
          <select id="filmDecade">
            <option value="">All</option>
            <option value="1960">1960s</option>
            <option value="1970">1970s</option>
            <option value="1980">1980s</option>
            <option value="1990">1990s</option>
            <option value="2000">2000s</option>
            <option value="2010">2010s</option>
          </select>
        </div>
        <div>
          <label>Type</label>
          <select id="filmType">
            <option value="">All</option>
            <option value="movie">Movies</option>
            <option value="tv">TV</option>
          </select>
        </div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="getFilmography()">Load</button></div>
      </div>
      <div class="result" id="filmResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f3c6;</span> Career Overview</h3>
      <button onclick="getCareerInfo()">Load Career Info</button>
      <div class="result" id="careerResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f4ac;</span> Chat With Chuck About His Career</h3>
      <p style="color:var(--text2);font-size:0.85rem;margin-bottom:0.75rem">Ask Chuck about his movies, stunts, and behind-the-scenes stories.</p>
      <div class="mini-chat">
        <div class="mini-chat-messages" id="actingChatMsgs"></div>
        <div class="mini-input-row">
          <input id="actingChatInput" placeholder="What was it like fighting Bruce Lee?" onkeydown="if(event.key==='Enter')sendMiniChat('acting','actingChatInput','actingChatMsgs')">
          <button onclick="sendMiniChat('acting','actingChatInput','actingChatMsgs')">Ask Chuck</button>
        </div>
      </div>
    </div>
  </div>

  <!-- WALKER -->
  <div class="panel" id="walker">
    <div class="card">
      <h3><span class="icon">&#x1f920;</span> Episode Lookup</h3>
      <div class="row">
        <div><label>Season</label><input id="walkerSeason" type="number" min="1" max="8" placeholder="1-8"></div>
        <div><label>Episode</label><input id="walkerEpisode" type="number" min="1" placeholder="#"></div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="getEpisode()">Get Episode</button></div>
      </div>
      <div class="result" id="episodeResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f4a2;</span> Walker Quotes</h3>
      <div class="row">
        <div><label>Topic (optional &mdash; generates a justice speech)</label><input id="quoteTopic" placeholder="justice, pizza delivery, code reviews..."></div>
        <div style="display:flex;align-items:flex-end;padding-bottom:0.75rem"><button onclick="getQuote()">Get Quote</button></div>
      </div>
      <div class="result" id="quoteResult"></div>
    </div>
    <div class="card">
      <h3><span class="icon">&#x1f4ac;</span> Talk to Walker</h3>
      <p style="color:var(--text2);font-size:0.85rem;margin-bottom:0.75rem">Chat with Cordell Walker about justice, episodes, or anything Texas Ranger.</p>
      <div class="mini-chat">
        <div class="mini-chat-messages" id="walkerChatMsgs"></div>
        <div class="mini-input-row">
          <input id="walkerChatInput" placeholder="Tell me about your toughest case..." onkeydown="if(event.key==='Enter')sendMiniChat('walker','walkerChatInput','walkerChatMsgs')">
          <button onclick="sendMiniChat('walker','walkerChatInput','walkerChatMsgs')">Ask Walker</button>
        </div>
      </div>
    </div>
  </div>
</main>

<script>
const MCP_URL = '/mcp';
let sessionId = null;
let reqId = 0;

// --- Mini chat state per context ---
const miniChatState = {};

// --- MCP transport ---
async function mcpCall(method, params = {}) {
  const body = { jsonrpc: '2.0', id: ++reqId, method, params };
  const headers = { 'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream' };
  if (sessionId) headers['mcp-session-id'] = sessionId;
  const resp = await fetch(MCP_URL, { method: 'POST', headers, body: JSON.stringify(body) });
  const sid = resp.headers.get('mcp-session-id');
  if (sid) sessionId = sid;
  const text = await resp.text();
  const lines = text.split('\\n');
  for (const line of lines) {
    if (line.startsWith('data: ')) return JSON.parse(line.slice(6));
  }
  return JSON.parse(text);
}

async function callTool(name, args = {}) {
  const resp = await mcpCall('tools/call', { name, arguments: args });
  if (resp.error) throw new Error(resp.error.message);
  const r = resp.result;
  if (r.structuredContent) return r.structuredContent;
  if (r.content && r.content[0]) {
    try { return JSON.parse(r.content[0].text); } catch { return r.content[0].text; }
  }
  return r;
}

async function init() {
  try {
    const resp = await mcpCall('initialize', {
      protocolVersion: '2025-03-26', capabilities: {},
      clientInfo: { name: 'chuck-norris-ui', version: '1.0' }
    });
    if (resp.result) {
      document.getElementById('statusDot').className = 'dot on';
      document.getElementById('statusText').textContent = 'Connected';
    }
  } catch (e) {
    document.getElementById('statusDot').className = 'dot off';
    document.getElementById('statusText').textContent = 'Disconnected';
  }
}

function loading(el) { el.innerHTML = '<span class="spinner"></span> Loading...'; el.className = 'result'; }
function showError(el, msg) { el.textContent = msg; el.className = 'result error'; }
function esc(s) { const d = document.createElement('div'); d.textContent = s; return d.innerHTML; }

// --- Tabs ---
document.querySelectorAll('.tab').forEach(tab => {
  tab.addEventListener('click', () => {
    document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p => p.classList.remove('active'));
    tab.classList.add('active');
    document.getElementById(tab.dataset.tab).classList.add('active');
  });
});

// --- Jokes ---
async function getRandomJoke() {
  const el = document.getElementById('randomJokeResult'); loading(el);
  try {
    const cat = document.getElementById('jokeCategory').value.trim();
    const joke = await callTool('get_random_joke', cat ? { category: cat } : {});
    el.innerHTML = '<div class="joke">' + esc(joke.value) + '</div>'
      + (joke.categories?.length ? '<div style="margin-top:0.4rem;color:var(--text3);font-size:0.8rem">' + joke.categories.join(', ') + '</div>' : '');
  } catch (e) { showError(el, e.message); }
}

async function searchJokes() {
  const el = document.getElementById('searchResult');
  const q = document.getElementById('searchQuery').value.trim();
  if (!q) { showError(el, 'Enter a search query'); return; }
  loading(el);
  try {
    const jokes = await callTool('search_jokes', { query: q });
    const list = Array.isArray(jokes) ? jokes : (jokes.result || []);
    if (!list.length) { el.innerHTML = 'No jokes found.'; return; }
    el.innerHTML = list.map(j => '<div class="joke" style="margin-bottom:0.6rem">' + esc(j.value) + '</div>').join('');
  } catch (e) { showError(el, e.message); }
}

async function listCategories() {
  const el = document.getElementById('categoriesResult'); loading(el);
  try {
    const cats = await callTool('list_categories');
    const list = Array.isArray(cats) ? cats : (cats.result || []);
    el.innerHTML = '<div class="categories">' + list.map(c =>
      '<span class="cat-tag" onclick="document.getElementById(\\'jokeCategory\\').value=\\'' + esc(c) + '\\';getRandomJoke()">' + esc(c) + '</span>'
    ).join('') + '</div>';
  } catch (e) { showError(el, e.message); }
}

// --- Mini Chat (shared) ---
async function sendMiniChat(context, inputId, msgsId) {
  const input = document.getElementById(inputId);
  const msgsEl = document.getElementById(msgsId);
  const msg = input.value.trim();
  if (!msg) return;
  input.value = '';

  if (!miniChatState[context]) miniChatState[context] = [];

  const userDiv = document.createElement('div');
  userDiv.className = 'mini-msg user';
  userDiv.textContent = msg;
  msgsEl.appendChild(userDiv);

  const loadDiv = document.createElement('div');
  loadDiv.className = 'mini-msg ai';
  loadDiv.innerHTML = '<span class="spinner"></span>';
  msgsEl.appendChild(loadDiv);
  msgsEl.scrollTop = msgsEl.scrollHeight;

  try {
    const resp = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ context, messages: miniChatState[context], user_message: msg }),
    });
    const data = await resp.json();
    msgsEl.removeChild(loadDiv);

    if (data.error) {
      const errDiv = document.createElement('div');
      errDiv.className = 'mini-msg ai';
      errDiv.style.color = 'var(--accent)';
      errDiv.textContent = data.error;
      msgsEl.appendChild(errDiv);
    } else {
      miniChatState[context] = data.messages;
      const aiDiv = document.createElement('div');
      aiDiv.className = 'mini-msg ai';
      aiDiv.textContent = data.response;
      msgsEl.appendChild(aiDiv);
    }
  } catch (e) {
    msgsEl.removeChild(loadDiv);
    const errDiv = document.createElement('div');
    errDiv.className = 'mini-msg ai';
    errDiv.style.color = 'var(--accent)';
    errDiv.textContent = e.message;
    msgsEl.appendChild(errDiv);
  }
  msgsEl.scrollTop = msgsEl.scrollHeight;
  input.focus();
}

// --- Martial Arts ---
async function getMartialArts() {
  const el = document.getElementById('martialResult');
  const name = document.getElementById('artName').value.trim();
  loading(el);
  try {
    const data = await callTool('get_martial_arts_info', name ? { name } : {});
    if (data.error) { showError(el, data.error); return; }
    if (Array.isArray(data)) {
      el.innerHTML = data.map(a => `
        <div class="art-card">
          <div class="art-name">${esc(a.name)} <span class="art-origin">(${esc(a.origin)})</span></div>
          <div style="margin-top:0.2rem;font-size:0.88rem">${esc(a.description)}</div>
          ${a.chuck_belt_rank ? '<div class="art-rank">Chuck\\'s rank: ' + esc(a.chuck_belt_rank) + '</div>' : ''}
        </div>
      `).join('');
    } else {
      el.innerHTML = `
        <div class="art-name">${esc(data.name)} <span class="art-origin">(${esc(data.origin)})</span></div>
        <div style="margin:0.4rem 0;font-size:0.88rem">${esc(data.description)}</div>
        ${data.chuck_belt_rank ? '<div class="art-rank">Chuck\\'s rank: ' + esc(data.chuck_belt_rank) + '</div>' : ''}
      `;
    }
  } catch (e) { showError(el, e.message); }
}

// --- Acting ---
async function getFilmography() {
  const el = document.getElementById('filmResult'); loading(el);
  try {
    const args = {};
    const decade = document.getElementById('filmDecade').value;
    const type = document.getElementById('filmType').value;
    if (decade) args.decade = parseInt(decade);
    if (type) args.type_filter = type;
    const data = await callTool('get_filmography', args);
    const list = Array.isArray(data) ? data : (data.result || []);
    if (!list.length) { el.innerHTML = 'No entries found.'; return; }
    el.innerHTML = list.map(f => `
      <div class="film-entry">
        <span class="film-title">${esc(f.title)}</span> <span class="film-meta">(${f.year}, ${f.type})</span>
        <div class="film-meta">Role: ${esc(f.role)}</div>
        ${f.fun_fact ? '<div class="film-fact">' + esc(f.fun_fact) + '</div>' : ''}
      </div>
    `).join('');
  } catch (e) { showError(el, e.message); }
}

async function getCareerInfo() {
  const el = document.getElementById('careerResult'); loading(el);
  try {
    const d = await callTool('get_acting_career_info');
    el.innerHTML = `
      <div style="margin-bottom:0.6rem"><div class="lbl">Name</div><strong>${esc(d.name)}</strong></div>
      <div style="margin-bottom:0.6rem"><div class="lbl">Born</div>${esc(d.born)}, ${esc(d.birthplace)}</div>
      <div style="margin-bottom:0.6rem"><div class="lbl">Bio</div>${esc(d.bio)}</div>
      <div style="margin-bottom:0.6rem"><div class="lbl">Career Highlights</div><ul class="highlight-list">${d.career_highlights.map(h => '<li>' + esc(h) + '</li>').join('')}</ul></div>
      <div style="margin-bottom:0.6rem"><div class="lbl">Awards</div><ul class="highlight-list">${d.awards.map(a => '<li>' + esc(a) + '</li>').join('')}</ul></div>
      <div><div class="lbl">Famous Roles</div><ul class="highlight-list">${d.famous_roles.map(r => '<li>' + esc(r) + '</li>').join('')}</ul></div>
    `;
  } catch (e) { showError(el, e.message); }
}

// --- Walker ---
async function getEpisode() {
  const el = document.getElementById('episodeResult'); loading(el);
  try {
    const args = {};
    const s = document.getElementById('walkerSeason').value;
    const e = document.getElementById('walkerEpisode').value;
    if (s) args.season = parseInt(s);
    if (e) args.episode = parseInt(e);
    const data = await callTool('get_walker_episode', args);
    if (data.error) { showError(el, data.error); return; }
    el.innerHTML = `
      <div class="ep-title">${esc(data.title)}</div>
      <div class="ep-meta">Season ${data.season}, Episode ${data.episode}</div>
      <div style="margin-bottom:0.4rem">${esc(data.synopsis)}</div>
      ${data.classic_moment ? '<div style="color:var(--gold);font-size:0.88rem"><div class="lbl">Classic Moment</div>' + esc(data.classic_moment) + '</div>' : ''}
    `;
  } catch (e) { showError(el, e.message); }
}

async function getQuote() {
  const el = document.getElementById('quoteResult'); loading(el);
  try {
    const topic = document.getElementById('quoteTopic').value.trim();
    const data = await callTool('walker_quote', topic ? { topic } : {});
    if (data.speech) {
      el.innerHTML = '<div style="font-style:italic;line-height:1.7;color:var(--text)">"' + esc(data.speech) + '"</div>';
    } else {
      el.innerHTML = '<div class="joke">"' + esc(data.quote) + '"</div>';
    }
  } catch (e) { showError(el, e.message); }
}

// --- Battle Chat ---
let chatMessages = [];
let chatChallenger = '';
let chatArt = '';
let chatActive = false;

function addChatBubble(author, text, isChuck) {
  const el = document.getElementById('chatMessages');
  const div = document.createElement('div');
  div.className = 'chat-msg ' + (isChuck ? 'chuck' : 'user');
  div.innerHTML = '<div class="msg-author">' + esc(author) + '</div>' + esc(text);
  el.appendChild(div);
  el.scrollTop = el.scrollHeight;
}

function addChatStatus(text) {
  const el = document.getElementById('chatMessages');
  const div = document.createElement('div');
  div.className = 'chat-status';
  div.textContent = text;
  el.appendChild(div);
  el.scrollTop = el.scrollHeight;
}

async function startBattleChat() {
  chatChallenger = document.getElementById('chatChallenger').value.trim() || 'Mysterious Stranger';
  chatArt = document.getElementById('chatArt').value;
  chatMessages = [];
  chatActive = true;
  document.getElementById('chatSetup').style.display = 'none';
  document.getElementById('chatContainer').style.display = 'flex';
  document.getElementById('chatMessages').innerHTML = '';
  addChatStatus(chatChallenger + ' vs Chuck Norris (' + chatArt + ')');
  await sendBattleMsg('*enters the ring and takes a fighting stance* I challenge you, Chuck Norris!');
}

async function sendChatMsg() {
  if (!chatActive) return;
  const input = document.getElementById('chatInput');
  const msg = input.value.trim();
  if (!msg) return;
  input.value = '';
  await sendBattleMsg(msg);
}

async function sendBattleMsg(msg) {
  const sendBtn = document.getElementById('chatSendBtn');
  sendBtn.disabled = true;
  addChatBubble(chatChallenger, msg, false);
  const typingDiv = document.createElement('div');
  typingDiv.className = 'chat-msg chuck';
  typingDiv.innerHTML = '<div class="msg-author">Chuck Norris</div><span class="spinner"></span>';
  const messagesEl = document.getElementById('chatMessages');
  messagesEl.appendChild(typingDiv);
  messagesEl.scrollTop = messagesEl.scrollHeight;
  try {
    const resp = await fetch('/api/battle-chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ challenger: chatChallenger, martial_art: chatArt, messages: chatMessages, user_message: msg }),
    });
    const data = await resp.json();
    messagesEl.removeChild(typingDiv);
    if (data.error) { addChatStatus('Error: ' + data.error); }
    else { chatMessages = data.messages; addChatBubble('Chuck Norris', data.response, true); }
  } catch (e) { messagesEl.removeChild(typingDiv); addChatStatus('Error: ' + e.message); }
  sendBtn.disabled = false;
  document.getElementById('chatInput').focus();
}

async function surrenderBattle() {
  if (!chatActive) return;
  chatActive = false;
  await sendBattleMsg('*drops to knees* I surrender! You win, Chuck Norris!');
  addChatStatus('Battle over. Chuck Norris wins. Obviously.');
  document.getElementById('chatSendBtn').disabled = true;
  setTimeout(() => {
    const btn = document.createElement('button');
    btn.className = 'btn-ghost';
    btn.textContent = 'New Battle';
    btn.style.marginTop = '0.5rem';
    btn.onclick = () => {
      document.getElementById('chatSetup').style.display = 'block';
      document.getElementById('chatContainer').style.display = 'none';
      chatMessages = []; chatActive = false;
    };
    document.getElementById('chatMessages').appendChild(btn);
  }, 500);
}

init();
</script>
</body>
</html>
"""
