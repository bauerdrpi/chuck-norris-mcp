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
    --bg: #1a1a2e;
    --surface: #16213e;
    --surface2: #0f3460;
    --accent: #e94560;
    --accent2: #ff6b6b;
    --text: #eee;
    --text-muted: #999;
    --gold: #f5c518;
    --green: #4ecca3;
    --radius: 10px;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
  }
  header {
    background: linear-gradient(135deg, var(--surface) 0%, var(--surface2) 100%);
    border-bottom: 3px solid var(--accent);
    padding: 1.5rem 2rem;
    text-align: center;
  }
  header h1 { font-size: 2rem; }
  header h1 span { color: var(--accent); }
  header p { color: var(--text-muted); margin-top: 0.3rem; }
  .status { font-size: 0.85rem; margin-top: 0.5rem; }
  .status .dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 4px; }
  .dot.on { background: var(--green); }
  .dot.off { background: var(--accent); }
  main { max-width: 1000px; margin: 0 auto; padding: 1.5rem; }
  .tabs {
    display: flex; flex-wrap: wrap; gap: 0.5rem;
    border-bottom: 2px solid var(--surface2);
    padding-bottom: 0.5rem; margin-bottom: 1.5rem;
  }
  .tab {
    background: var(--surface); border: 1px solid var(--surface2);
    color: var(--text-muted); padding: 0.5rem 1rem; border-radius: var(--radius) var(--radius) 0 0;
    cursor: pointer; font-size: 0.9rem; transition: all 0.2s;
  }
  .tab:hover { color: var(--text); border-color: var(--accent); }
  .tab.active { background: var(--surface2); color: var(--gold); border-color: var(--accent); }
  .panel { display: none; }
  .panel.active { display: block; }
  .card {
    background: var(--surface); border: 1px solid var(--surface2);
    border-radius: var(--radius); padding: 1.5rem; margin-bottom: 1rem;
  }
  .card h3 { color: var(--accent2); margin-bottom: 1rem; font-size: 1.1rem; }
  label { display: block; color: var(--text-muted); font-size: 0.85rem; margin-bottom: 0.3rem; }
  input, select {
    width: 100%; padding: 0.6rem 0.8rem; background: var(--bg); border: 1px solid var(--surface2);
    color: var(--text); border-radius: 6px; font-size: 0.95rem; margin-bottom: 0.8rem;
  }
  input:focus, select:focus { outline: none; border-color: var(--accent); }
  .row { display: flex; gap: 1rem; }
  .row > * { flex: 1; }
  button {
    background: linear-gradient(135deg, var(--accent) 0%, var(--accent2) 100%);
    color: #fff; border: none; padding: 0.7rem 1.5rem; border-radius: 6px;
    cursor: pointer; font-size: 0.95rem; font-weight: 600; transition: opacity 0.2s;
  }
  button:hover { opacity: 0.85; }
  button:disabled { opacity: 0.5; cursor: not-allowed; }
  button.secondary {
    background: var(--surface2); border: 1px solid var(--accent);
  }
  .result {
    background: var(--bg); border: 1px solid var(--surface2); border-radius: 6px;
    padding: 1rem; margin-top: 1rem; min-height: 60px;
    white-space: pre-wrap; word-break: break-word; font-size: 0.9rem; line-height: 1.6;
  }
  .result.error { border-color: var(--accent); color: var(--accent2); }
  .result .joke { font-size: 1.1rem; color: var(--gold); }
  .result .label { color: var(--text-muted); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 0.05em; }
  .result .value { margin-bottom: 0.5rem; }
  .battle-winner { color: var(--gold); font-size: 1.3rem; font-weight: bold; text-align: center; margin-bottom: 0.5rem; }
  .battle-narrative { color: var(--text); font-style: italic; line-height: 1.7; }
  .battle-quote { color: var(--green); margin-top: 0.8rem; border-left: 3px solid var(--green); padding-left: 0.8rem; }
  .film-entry { padding: 0.6rem 0; border-bottom: 1px solid var(--surface2); }
  .film-entry:last-child { border-bottom: none; }
  .film-title { color: var(--gold); font-weight: 600; }
  .film-meta { color: var(--text-muted); font-size: 0.85rem; }
  .film-fact { color: var(--green); font-size: 0.85rem; margin-top: 0.2rem; }
  .episode-title { color: var(--gold); font-size: 1.1rem; font-weight: 600; }
  .episode-meta { color: var(--text-muted); font-size: 0.85rem; margin-bottom: 0.5rem; }
  .speech { font-style: italic; line-height: 1.8; color: var(--text); }
  .categories { display: flex; flex-wrap: wrap; gap: 0.4rem; }
  .cat-tag {
    background: var(--surface2); padding: 0.3rem 0.7rem; border-radius: 20px;
    font-size: 0.8rem; color: var(--green); cursor: pointer; transition: all 0.2s;
  }
  .cat-tag:hover { background: var(--accent); color: #fff; }
  .spinner { display: inline-block; width: 16px; height: 16px; border: 2px solid var(--text-muted); border-top-color: var(--accent); border-radius: 50%; animation: spin 0.6s linear infinite; margin-right: 0.5rem; vertical-align: middle; }
  @keyframes spin { to { transform: rotate(360deg); } }
  .art-card { padding: 0.8rem 0; border-bottom: 1px solid var(--surface2); }
  .art-card:last-child { border-bottom: none; }
  .art-name { color: var(--gold); font-weight: 600; }
  .art-origin { color: var(--text-muted); font-size: 0.85rem; }
  .art-rank { color: var(--green); font-size: 0.85rem; margin-top: 0.2rem; }
  .highlight-list li { margin-bottom: 0.4rem; color: var(--text); }
  .highlight-list li::marker { color: var(--accent); }
</style>
</head>
<body>

<header>
  <h1>&#x1f94b; <span>Chuck Norris</span> MCP Server</h1>
  <p>Jokes &bull; Martial Arts &bull; Battles &bull; Walker Texas Ranger</p>
  <div class="status"><span class="dot" id="statusDot"></span><span id="statusText">Connecting...</span></div>
</header>

<main>
  <div class="tabs">
    <div class="tab active" data-tab="jokes">Jokes</div>
    <div class="tab" data-tab="martial">Martial Arts</div>
    <div class="tab" data-tab="battle">Battle</div>
    <div class="tab" data-tab="acting">Acting Career</div>
    <div class="tab" data-tab="walker">Walker Texas Ranger</div>
  </div>

  <!-- JOKES -->
  <div class="panel active" id="jokes">
    <div class="card">
      <h3>Random Joke</h3>
      <div class="row">
        <div><label>Category (optional)</label><input id="jokeCategory" placeholder="e.g. dev, science, animal"></div>
        <div style="display:flex;align-items:flex-end"><button onclick="getRandomJoke()">Get Joke</button></div>
      </div>
      <div class="result" id="randomJokeResult"></div>
    </div>
    <div class="card">
      <h3>Search Jokes</h3>
      <div class="row">
        <div><label>Query</label><input id="searchQuery" placeholder="e.g. roundhouse, computer"></div>
        <div style="display:flex;align-items:flex-end"><button onclick="searchJokes()">Search</button></div>
      </div>
      <div class="result" id="searchResult"></div>
    </div>
    <div class="card">
      <h3>Categories</h3>
      <button onclick="listCategories()">Load Categories</button>
      <div class="result" id="categoriesResult"></div>
    </div>
  </div>

  <!-- MARTIAL ARTS -->
  <div class="panel" id="martial">
    <div class="card">
      <h3>Martial Arts Info</h3>
      <div class="row">
        <div><label>Name (blank = list all)</label><input id="artName" placeholder="e.g. karate, brazilian jiu-jitsu"></div>
        <div style="display:flex;align-items:flex-end"><button onclick="getMartialArts()">Look Up</button></div>
      </div>
      <div class="result" id="martialResult"></div>
    </div>
  </div>

  <!-- BATTLE -->
  <div class="panel" id="battle">
    <div class="card">
      <h3>Battle Chuck Norris</h3>
      <p style="color:var(--text-muted);margin-bottom:1rem;font-size:0.9rem">Choose one of Chuck's martial arts and send a challenger. Spoiler: Chuck always wins.</p>
      <div class="row">
        <div><label>Challenger Name</label><input id="challengerName" placeholder="e.g. Batman, Superman"></div>
        <div>
          <label>Martial Art</label>
          <select id="battleArt">
            <option value="Tang Soo Do">Tang Soo Do</option>
            <option value="Brazilian Jiu-Jitsu">Brazilian Jiu-Jitsu</option>
            <option value="Chun Kuk Do">Chun Kuk Do</option>
            <option value="Taekwondo">Taekwondo</option>
            <option value="Karate" selected>Karate</option>
            <option value="Judo">Judo</option>
          </select>
        </div>
      </div>
      <button onclick="doBattle()">Fight!</button>
      <div class="result" id="battleResult"></div>
    </div>
  </div>

  <!-- ACTING -->
  <div class="panel" id="acting">
    <div class="card">
      <h3>Filmography</h3>
      <div class="row">
        <div>
          <label>Decade (optional)</label>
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
          <label>Type (optional)</label>
          <select id="filmType">
            <option value="">All</option>
            <option value="movie">Movies</option>
            <option value="tv">TV</option>
          </select>
        </div>
        <div style="display:flex;align-items:flex-end"><button onclick="getFilmography()">Load</button></div>
      </div>
      <div class="result" id="filmResult"></div>
    </div>
    <div class="card">
      <h3>Career Overview</h3>
      <button onclick="getCareerInfo()">Load Career Info</button>
      <div class="result" id="careerResult"></div>
    </div>
  </div>

  <!-- WALKER -->
  <div class="panel" id="walker">
    <div class="card">
      <h3>Episode Lookup</h3>
      <div class="row">
        <div><label>Season (optional)</label><input id="walkerSeason" type="number" min="1" max="8" placeholder="1-8"></div>
        <div><label>Episode (optional)</label><input id="walkerEpisode" type="number" min="1" placeholder="Episode #"></div>
        <div style="display:flex;align-items:flex-end"><button onclick="getEpisode()">Get Episode</button></div>
      </div>
      <div class="result" id="episodeResult"></div>
    </div>
    <div class="card">
      <h3>Walker Quotes</h3>
      <div class="row">
        <div><label>Topic (optional — generates a justice speech)</label><input id="quoteTopic" placeholder="e.g. justice, pizza delivery, code reviews"></div>
        <div style="display:flex;align-items:flex-end"><button onclick="getQuote()">Get Quote</button></div>
      </div>
      <div class="result" id="quoteResult"></div>
    </div>
  </div>
</main>

<script>
const MCP_URL = '/mcp';
let sessionId = null;
let reqId = 0;

// --- MCP transport ---
async function mcpCall(method, params = {}) {
  const body = { jsonrpc: '2.0', id: ++reqId, method, params };
  const headers = { 'Content-Type': 'application/json', 'Accept': 'application/json, text/event-stream' };
  if (sessionId) headers['mcp-session-id'] = sessionId;
  const resp = await fetch(MCP_URL, { method: 'POST', headers, body: JSON.stringify(body) });
  const sid = resp.headers.get('mcp-session-id');
  if (sid) sessionId = sid;
  const text = await resp.text();
  // Parse SSE or JSON
  const lines = text.split('\\n');
  for (const line of lines) {
    if (line.startsWith('data: ')) {
      return JSON.parse(line.slice(6));
    }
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
      protocolVersion: '2025-03-26',
      capabilities: {},
      clientInfo: { name: 'chuck-norris-ui', version: '1.0' }
    });
    if (resp.result) {
      document.getElementById('statusDot').className = 'dot on';
      document.getElementById('statusText').textContent = 'Connected to ' + resp.result.serverInfo.name;
    }
  } catch (e) {
    document.getElementById('statusDot').className = 'dot off';
    document.getElementById('statusText').textContent = 'Connection failed: ' + e.message;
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
  const el = document.getElementById('randomJokeResult');
  loading(el);
  try {
    const cat = document.getElementById('jokeCategory').value.trim();
    const args = cat ? { category: cat } : {};
    const joke = await callTool('get_random_joke', args);
    el.innerHTML = '<div class="joke">' + esc(joke.value) + '</div>'
      + (joke.categories?.length ? '<div style="margin-top:0.5rem"><span class="label">Categories:</span> ' + joke.categories.join(', ') + '</div>' : '');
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
    el.innerHTML = list.map(j => '<div class="joke" style="margin-bottom:0.8rem">' + esc(j.value) + '</div>').join('');
  } catch (e) { showError(el, e.message); }
}

async function listCategories() {
  const el = document.getElementById('categoriesResult');
  loading(el);
  try {
    const cats = await callTool('list_categories');
    const list = Array.isArray(cats) ? cats : (cats.result || []);
    el.innerHTML = '<div class="categories">' + list.map(c =>
      '<span class="cat-tag" onclick="document.getElementById(\\'jokeCategory\\').value=\\'' + esc(c) + '\\';document.querySelectorAll(\\'.tab\\')[0].click();">' + esc(c) + '</span>'
    ).join('') + '</div>';
  } catch (e) { showError(el, e.message); }
}

// --- Martial Arts ---
async function getMartialArts() {
  const el = document.getElementById('martialResult');
  const name = document.getElementById('artName').value.trim();
  loading(el);
  try {
    const args = name ? { name } : {};
    const data = await callTool('get_martial_arts_info', args);
    if (data.error) { showError(el, data.error); return; }
    if (Array.isArray(data)) {
      el.innerHTML = data.map(a => `
        <div class="art-card">
          <div class="art-name">${esc(a.name)} <span class="art-origin">(${esc(a.origin)})</span></div>
          <div style="margin-top:0.3rem">${esc(a.description)}</div>
          ${a.chuck_belt_rank ? '<div class="art-rank">Chuck\\'s rank: ' + esc(a.chuck_belt_rank) + '</div>' : ''}
        </div>
      `).join('');
    } else {
      el.innerHTML = `
        <div class="art-name">${esc(data.name)} <span class="art-origin">(${esc(data.origin)})</span></div>
        <div style="margin:0.5rem 0">${esc(data.description)}</div>
        ${data.chuck_belt_rank ? '<div class="art-rank">Chuck\\'s rank: ' + esc(data.chuck_belt_rank) + '</div>' : ''}
      `;
    }
  } catch (e) { showError(el, e.message); }
}

// --- Battle ---
async function doBattle() {
  const el = document.getElementById('battleResult');
  const challenger = document.getElementById('challengerName').value.trim() || 'an unnamed challenger';
  const art = document.getElementById('battleArt').value;
  loading(el);
  try {
    const data = await callTool('battle_chuck_norris', { challenger_name: challenger, martial_art: art });
    if (data.error) { showError(el, data.error); return; }
    el.innerHTML = `
      <div class="battle-winner">&#x1f3c6; Winner: ${esc(data.winner)} &#x1f3c6;</div>
      <div class="battle-narrative">${esc(data.outcome)}</div>
      <div class="battle-quote">"${esc(data.chuck_quote)}"</div>
    `;
  } catch (e) { showError(el, e.message); }
}

// --- Acting ---
async function getFilmography() {
  const el = document.getElementById('filmResult');
  loading(el);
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
  const el = document.getElementById('careerResult');
  loading(el);
  try {
    const d = await callTool('get_acting_career_info');
    el.innerHTML = `
      <div style="margin-bottom:0.8rem"><span class="label">Name</span><br><strong>${esc(d.name)}</strong></div>
      <div style="margin-bottom:0.8rem"><span class="label">Born</span><br>${esc(d.born)}, ${esc(d.birthplace)}</div>
      <div style="margin-bottom:0.8rem"><span class="label">Bio</span><br>${esc(d.bio)}</div>
      <div style="margin-bottom:0.8rem"><span class="label">Career Highlights</span><ul class="highlight-list">${d.career_highlights.map(h => '<li>' + esc(h) + '</li>').join('')}</ul></div>
      <div style="margin-bottom:0.8rem"><span class="label">Awards</span><ul class="highlight-list">${d.awards.map(a => '<li>' + esc(a) + '</li>').join('')}</ul></div>
      <div><span class="label">Famous Roles</span><ul class="highlight-list">${d.famous_roles.map(r => '<li>' + esc(r) + '</li>').join('')}</ul></div>
    `;
  } catch (e) { showError(el, e.message); }
}

// --- Walker ---
async function getEpisode() {
  const el = document.getElementById('episodeResult');
  loading(el);
  try {
    const args = {};
    const s = document.getElementById('walkerSeason').value;
    const e = document.getElementById('walkerEpisode').value;
    if (s) args.season = parseInt(s);
    if (e) args.episode = parseInt(e);
    const data = await callTool('get_walker_episode', args);
    if (data.error) { showError(el, data.error); return; }
    el.innerHTML = `
      <div class="episode-title">${esc(data.title)}</div>
      <div class="episode-meta">Season ${data.season}, Episode ${data.episode}</div>
      <div style="margin-bottom:0.5rem">${esc(data.synopsis)}</div>
      ${data.classic_moment ? '<div style="color:var(--gold)"><span class="label">Classic Moment</span><br>' + esc(data.classic_moment) + '</div>' : ''}
    `;
  } catch (e) { showError(el, e.message); }
}

async function getQuote() {
  const el = document.getElementById('quoteResult');
  loading(el);
  try {
    const topic = document.getElementById('quoteTopic').value.trim();
    const args = topic ? { topic } : {};
    const data = await callTool('walker_quote', args);
    if (data.speech) {
      el.innerHTML = '<div class="speech">"' + esc(data.speech) + '"</div>';
    } else {
      el.innerHTML = '<div class="joke">"' + esc(data.quote) + '"</div>';
    }
  } catch (e) { showError(el, e.message); }
}

init();
</script>
</body>
</html>
"""
