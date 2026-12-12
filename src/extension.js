const path = require("path");
const vscode = require("vscode");

const DARK_THEME = "Sorcerer Supreme — Astral Sanctum (Dark)";
const LIGHT_THEME = "Sorcerer Supreme — Kamar-Taj Parchment (Light)";
const ICON_THEME_ID = "sorcerer-supreme-icons";

const MOTION_PRESET = {
  "editor.cursorBlinking": "phase",
  "editor.cursorSmoothCaretAnimation": "on",
  "editor.smoothScrolling": true,
  "workbench.list.smoothScrolling": true,
  "terminal.integrated.smoothScrolling": true,
  "editor.hover.delay": 180,
  "editor.stickyScroll.enabled": true,
  "workbench.tree.enableStickyScroll": true,
  "workbench.tree.renderIndentGuides": "always",
  "breadcrumbs.enabled": true,
  "editor.bracketPairColorization.enabled": true,
  "editor.guides.bracketPairs": "active",
  "editor.guides.highlightActiveIndentation": true,
};

/**
 * @param {vscode.ExtensionContext} context
 */
function activate(context) {
  let portalPanel = undefined;

  const statusItem = vscode.window.createStatusBarItem(
    vscode.StatusBarAlignment.Right,
    100
  );
  statusItem.command = "sorcererSupreme.openPortal";
  context.subscriptions.push(statusItem);

  function updateStatusBar() {
    const activeTheme = vscode.workspace
      .getConfiguration("workbench")
      .get("colorTheme");
    const isLight = activeTheme === LIGHT_THEME;
    statusItem.text = isLight ? "$(sun) Sanctum Light" : "$(sparkle) Sanctum";
    statusItem.tooltip =
      "Sorcerer Supreme Theme — Click to open the Sanctum Portal";
    statusItem.show();
  }

  function getState() {
    const wb = vscode.workspace.getConfiguration("workbench");
    const ed = vscode.workspace.getConfiguration("editor");
    const colorTheme = wb.get("colorTheme");
    const iconTheme = wb.get("iconTheme");
    return {
      colorTheme,
      isDark: colorTheme === DARK_THEME,
      isLight: colorTheme === LIGHT_THEME,
      iconsActive: iconTheme === ICON_THEME_ID,
      smoothMotion:
        ed.get("cursorSmoothCaretAnimation") === "on" &&
        ed.get("smoothScrolling") === true,
    };
  }

  function syncPortal() {
    if (portalPanel) {
      portalPanel.webview.postMessage({ type: "state", state: getState() });
    }
  }

  async function setColorTheme(label) {
    await vscode.workspace
      .getConfiguration("workbench")
      .update("colorTheme", label, vscode.ConfigurationTarget.Global);
    updateStatusBar();
    syncPortal();
  }

  async function activateIconPack() {
    await vscode.workspace
      .getConfiguration("workbench")
      .update("iconTheme", ICON_THEME_ID, vscode.ConfigurationTarget.Global);
    syncPortal();
    vscode.window.showInformationMessage(
      "Sorcerer Supreme Mystic Icons activated."
    );
  }

  async function applyMotionPreset() {
    const rootCfg = vscode.workspace.getConfiguration();
    for (const [key, value] of Object.entries(MOTION_PRESET)) {
      await rootCfg.update(key, value, vscode.ConfigurationTarget.Global);
    }
    syncPortal();
    vscode.window.showInformationMessage(
      "Applied Sorcerer Supreme smooth caret, hover & navigation settings."
    );
  }

  async function copyCustomCssPath() {
    const cssPath = path.join(
      context.extensionPath,
      "assets",
      "sorcerer-supreme-fx.css"
    );
    const fileUri = vscode.Uri.file(cssPath).toString();
    await vscode.env.clipboard.writeText(fileUri);
    vscode.window.showInformationMessage(
      `Copied animated CSS URI (${fileUri}). Add it to "vscode_custom_css.imports" if using Custom CSS and JS Loader.`
    );
  }

  context.subscriptions.push(
    vscode.commands.registerCommand("sorcererSupreme.toggleMode", async () => {
      const current = vscode.workspace
        .getConfiguration("workbench")
        .get("colorTheme");
      const next = current === LIGHT_THEME ? DARK_THEME : LIGHT_THEME;
      await setColorTheme(next);
    })
  );

  context.subscriptions.push(
    vscode.commands.registerCommand(
      "sorcererSupreme.activateIconPack",
      activateIconPack
    )
  );

  context.subscriptions.push(
    vscode.commands.registerCommand(
      "sorcererSupreme.applyMotionPreset",
      applyMotionPreset
    )
  );

  context.subscriptions.push(
    vscode.commands.registerCommand(
      "sorcererSupreme.copyCustomCssPath",
      copyCustomCssPath
    )
  );

  context.subscriptions.push(
    vscode.commands.registerCommand("sorcererSupreme.openPortal", () => {
      if (portalPanel) {
        portalPanel.reveal(vscode.ViewColumn.One);
        syncPortal();
        return;
      }

      portalPanel = vscode.window.createWebviewPanel(
        "sorcererSupremePortal",
        "Sanctum Sanctorum Portal",
        vscode.ViewColumn.One,
        {
          enableScripts: true,
          retainContextWhenHidden: true,
        }
      );

      portalPanel.webview.html = getPortalHtml(getState());

      portalPanel.webview.onDidReceiveMessage(
        async (msg) => {
          if (msg.type === "setDark") {
            await setColorTheme(DARK_THEME);
          } else if (msg.type === "setLight") {
            await setColorTheme(LIGHT_THEME);
          } else if (msg.type === "setIcons") {
            await activateIconPack();
          } else if (msg.type === "applyMotion") {
            await applyMotionPreset();
          } else if (msg.type === "copyCss") {
            await copyCustomCssPath();
          }
        },
        undefined,
        context.subscriptions
      );

      portalPanel.onDidDispose(
        () => {
          portalPanel = undefined;
        },
        undefined,
        context.subscriptions
      );
    })
  );

  context.subscriptions.push(
    vscode.workspace.onDidChangeConfiguration((e) => {
      if (
        e.affectsConfiguration("workbench.colorTheme") ||
        e.affectsConfiguration("workbench.iconTheme") ||
        e.affectsConfiguration("editor.cursorSmoothCaretAnimation")
      ) {
        updateStatusBar();
        syncPortal();
      }
    })
  );

  updateStatusBar();
}

function getPortalHtml(initialState) {
  const serialized = JSON.stringify(initialState);
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sanctum Sanctorum Portal</title>
  <style>
    :root {
      --bg: #0e0d1a;
      --card: rgba(28, 25, 48, 0.84);
      --border: rgba(226, 178, 82, 0.34);
      --fg: #f6e8c6;
      --muted: #9aa3a7;
      --gold: #e2b252;
      --emerald: #5ad7af;
      --crimson: #9e2a2d;
      --violet: #673081;
    }
    body.light {
      --bg: #f6efe0;
      --card: rgba(255, 250, 240, 0.88);
      --border: rgba(168, 100, 8, 0.35);
      --fg: #1a162b;
      --muted: #5a5270;
      --gold: #a86408;
      --emerald: #0e7a5d;
      --crimson: #9e2a2d;
      --violet: #673081;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: radial-gradient(circle at 20% 20%, rgba(103, 48, 129, 0.25), transparent 55%),
                  radial-gradient(circle at 80% 80%, rgba(90, 215, 175, 0.14), transparent 50%),
                  var(--bg);
      color: var(--fg);
      overflow-x: hidden;
      transition: background 0.35s ease, color 0.35s ease;
    }
    canvas#mandala {
      position: fixed;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 0;
    }
    .wrap {
      position: relative;
      z-index: 1;
      max-width: 900px;
      margin: 0 auto;
      padding: 36px 24px 48px;
      display: grid;
      gap: 20px;
    }
    .hero {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 24px 28px;
      backdrop-filter: blur(12px);
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.28);
    }
    .badge {
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      padding: 4px 10px;
      border-radius: 999px;
      background: linear-gradient(90deg, var(--crimson), var(--violet));
      color: #fffaf0;
      margin-bottom: 10px;
    }
    h1 {
      margin: 0 0 8px;
      font-size: 26px;
      background: linear-gradient(90deg, var(--gold), var(--emerald));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    p {
      margin: 0;
      color: var(--muted);
      line-height: 1.55;
    }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 14px;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 18px;
      backdrop-filter: blur(10px);
      display: flex;
      flex-direction: column;
      gap: 10px;
      transition: transform 0.18s ease, border-color 0.18s ease;
    }
    .card:hover {
      transform: translateY(-2px);
      border-color: var(--gold);
    }
    .card h3 {
      margin: 0;
      font-size: 15px;
      color: var(--gold);
    }
    .status {
      font-size: 12px;
      color: var(--emerald);
      font-weight: 600;
    }
    button {
      cursor: pointer;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 10px 14px;
      font-weight: 600;
      font-size: 13px;
      color: #fffaf0;
      background: linear-gradient(135deg, #9e2a2d, #673081);
      transition: transform 0.15s ease, filter 0.15s ease;
    }
    button:hover {
      transform: translateY(-1px);
      filter: brightness(1.12);
    }
    button.secondary {
      background: transparent;
      color: var(--fg);
    }
    .swatches {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 8px;
    }
    .swatch {
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 5px 10px;
      border-radius: 999px;
      border: 1px solid var(--border);
      font-size: 12px;
      background: rgba(0, 0, 0, 0.12);
    }
    .dot {
      width: 12px;
      height: 12px;
      border-radius: 50%;
      border: 1px solid rgba(255,255,255,0.3);
    }
  </style>
</head>
<body>
  <canvas id="mandala"></canvas>
  <div class="wrap">
    <div class="hero">
      <span class="badge">Sanctum Sanctorum // Earth-616</span>
      <h1>Sorcerer Supreme Theme Control</h1>
      <p>Switch between Astral Sanctum (Dark) and Kamar-Taj Parchment (Light), activate the gradient SVG Mystic Icon Pack, enable smooth caret &amp; navigation animations, or copy the optional workbench gradient CSS.</p>
      <div class="swatches">
        <span class="swatch"><span class="dot" style="background:#0e0d1a"></span>Astral Void</span>
        <span class="swatch"><span class="dot" style="background:#f6efe0"></span>Kamar-Taj Parchment</span>
        <span class="swatch"><span class="dot" style="background:#e2b252"></span>Eldritch Gold</span>
        <span class="swatch"><span class="dot" style="background:#5ad7af"></span>Agamotto Emerald</span>
        <span class="swatch"><span class="dot" style="background:#9e2a2d"></span>Cloak Crimson</span>
        <span class="swatch"><span class="dot" style="background:#673081"></span>Dark Dimension</span>
      </div>
    </div>

    <div class="grid">
      <div class="card">
        <h3>1. Astral Sanctum (Dark)</h3>
        <div class="status" id="dark-status"></div>
        <p>Deep Astral Void chrome, Sanctum Slate editor, Eldritch Gold &amp; Agamotto Emerald syntax.</p>
        <button onclick="send('setDark')">Activate Dark Mode</button>
      </div>
      <div class="card">
        <h3>2. Kamar-Taj Parchment (Light)</h3>
        <div class="status" id="light-status"></div>
        <p>Warm illuminated vellum canvas with high-contrast astral ink, amber gold, and jade accents.</p>
        <button onclick="send('setLight')">Activate Light Mode</button>
      </div>
      <div class="card">
        <h3>3. Mystic SVG Icon Pack</h3>
        <div class="status" id="icons-status"></div>
        <p>37 gradient-shaded SVG icons: Eye of Agamotto configs, Seal of Vishanti root, and glowing rune folders.</p>
        <button onclick="send('setIcons')">Activate Mystic Icons</button>
      </div>
      <div class="card">
        <h3>4. Smooth Motion &amp; Navigation</h3>
        <div class="status" id="motion-status"></div>
        <p>Enables phase cursor blinking, smooth caret animation, smooth scrolling, sticky scroll &amp; bracket guides.</p>
        <button onclick="send('applyMotion')">Apply Motion Preset</button>
      </div>
    </div>

    <div class="card">
      <h3>5. Workbench CSS Gradients &amp; Hover Glow (Optional)</h3>
      <p>VS Code's native theme schema only permits solid/alpha colors on workbench chrome. To unlock animated active-tab gradients, blurred hover popups, and glowing activity icons across VS Code itself, install <strong>Custom CSS and JS Loader</strong> and add our included <code>assets/sorcerer-supreme-fx.css</code>.</p>
      <div>
        <button class="secondary" onclick="send('copyCss')">Copy CSS File URI for Custom CSS Loader</button>
      </div>
    </div>
  </div>

  <script>
    const vscode = acquireVsCodeApi();
    let state = ${serialized};

    function send(type) {
      vscode.postMessage({ type });
    }

    function renderState() {
      document.body.classList.toggle("light", !!state.isLight);
      document.getElementById("dark-status").textContent = state.isDark ? "● Active" : "Inactive";
      document.getElementById("light-status").textContent = state.isLight ? "● Active" : "Inactive";
      document.getElementById("icons-status").textContent = state.iconsActive ? "● Active" : "Inactive";
      document.getElementById("motion-status").textContent = state.smoothMotion ? "● Enabled" : "Default";
    }

    window.addEventListener("message", (event) => {
      if (event.data && event.data.type === "state") {
        state = event.data.state;
        renderState();
      }
    });
    renderState();

    // 60fps Eldritch Mandala + Embers Canvas
    const canvas = document.getElementById("mandala");
    const ctx = canvas.getContext("2d");
    let w = 0, h = 0, t = 0;
    const embers = Array.from({ length: 34 }, () => ({
      x: Math.random(),
      y: Math.random(),
      r: 1 + Math.random() * 2.2,
      vy: 0.0003 + Math.random() * 0.0007,
      a: 0.25 + Math.random() * 0.55
    }));

    function resize() {
      w = canvas.width = window.innerWidth * devicePixelRatio;
      h = canvas.height = window.innerHeight * devicePixelRatio;
    }
    window.addEventListener("resize", resize);
    resize();

    function draw() {
      t += 0.008;
      ctx.clearRect(0, 0, w, h);
      const isLight = document.body.classList.contains("light");
      const gold = isLight ? "rgba(168, 100, 8, 0.16)" : "rgba(226, 178, 82, 0.14)";
      const emerald = isLight ? "rgba(14, 122, 93, 0.14)" : "rgba(90, 215, 175, 0.13)";

      const cx = w * 0.82;
      const cy = h * 0.24;
      const rad = Math.min(w, h) * 0.28;

      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(t * 0.35);
      ctx.strokeStyle = gold;
      ctx.lineWidth = 1.5 * devicePixelRatio;
      ctx.beginPath();
      ctx.arc(0, 0, rad, 0, Math.PI * 2);
      ctx.stroke();

      for (let i = 0; i < 2; i++) {
        ctx.save();
        ctx.rotate((i * Math.PI) / 4);
        ctx.strokeRect(-rad * 0.7, -rad * 0.7, rad * 1.4, rad * 1.4);
        ctx.restore();
      }
      ctx.restore();

      ctx.save();
      ctx.translate(cx, cy);
      ctx.rotate(-t * 0.55);
      ctx.strokeStyle = emerald;
      ctx.lineWidth = 1.2 * devicePixelRatio;
      ctx.beginPath();
      ctx.arc(0, 0, rad * 0.52, 0, Math.PI * 2);
      ctx.stroke();
      ctx.restore();

      for (const e of embers) {
        e.y -= e.vy;
        if (e.y < -0.02) { e.y = 1.02; e.x = Math.random(); }
        ctx.fillStyle = isLight
          ? \`rgba(168, 100, 8, \${e.a * 0.45})\`
          : \`rgba(226, 178, 82, \${e.a})\`;
        ctx.beginPath();
        ctx.arc(e.x * w, e.y * h, e.r * devicePixelRatio, 0, Math.PI * 2);
        ctx.fill();
      }

      requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
  </script>
</body>
</html>`;
}

function deactivate() {}

module.exports = {
  activate,
  deactivate,
};

