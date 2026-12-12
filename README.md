# Sorcerer Supreme — VS Code Theme & Mystic Icon Pack

[![VS Code Marketplace](https://img.shields.io/badge/VS%20Code%20Marketplace-azhar22k.sorcerer--supreme--theme-e2b252?style=flat-square&logo=visualstudiocode&logoColor=white)](https://marketplace.visualstudio.com/items?itemName=azhar22k.sorcerer-supreme-theme)
[![GitHub Release](https://img.shields.io/github/v/release/azhar22k/sorcerer-supreme-vscode-theme?style=flat-square&color=5ad7af)](https://github.com/azhar22k/sorcerer-supreme-vscode-theme/releases/tag/v0.2.1)
[![License: MIT](https://img.shields.io/badge/License-MIT-9e2a2d?style=flat-square)](LICENSE)

A full **Doctor Strange / Sorcerer Supreme** Visual Studio Code extension inspired by the **Sanctum Sanctorum**, **Kamar-Taj**, **Eye of Agamotto**, **Cloak of Levitation**, and **Dark Dimension** — built to match [`sorcerer-supreme-chrome-theme`](https://github.com/azhar22k/sorcerer-supreme-chrome-theme).

![Sorcerer Supreme Theme — Astral Sanctum (Dark) & Kamar-Taj Parchment (Light)](assets/preview-banner.png)

## Installation

### 1. Install from the VS Code Marketplace

- **Marketplace Store Page:** [Sorcerer Supreme Theme on Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=azhar22k.sorcerer-supreme-theme) — click **Install** on the store page to redirect directly into VS Code.
- **Direct VS Code Redirect URI:** Paste `vscode:extension/azhar22k.sorcerer-supreme-theme` into your browser address bar to open the extension directly in VS Code.
- **VS Code Quick Open:** Press `Cmd+P` (macOS) or `Ctrl+P` (Windows/Linux), paste the command below, and press `Enter`:
  ```text
  ext install azhar22k.sorcerer-supreme-theme
  ```
- **VS Code Extensions View:** Open Extensions (`Cmd+Shift+X` / `Ctrl+Shift+X`), search for `Sorcerer Supreme Theme` (`azhar22k.sorcerer-supreme-theme`), and click **Install**.
- **Command Line:**
  ```bash
  code --install-extension azhar22k.sorcerer-supreme-theme
  ```

### 2. Manual Installation from `.vsix`

1. Download `sorcerer-supreme-theme-0.2.1.vsix` from the [GitHub Releases](https://github.com/azhar22k/sorcerer-supreme-vscode-theme/releases/tag/v0.2.1) page (or build it from source with `npx @vscode/vsce package`).
2. Install the `.vsix` file using either method:
   - **VS Code UI:**
     1. Open the **Extensions** view (`Cmd+Shift+X` / `Ctrl+Shift+X`).
     2. Click the `...` (**Views and More Actions**) menu at the top-right of the Extensions sidebar.
     3. Choose **Install from VSIX...** and select `sorcerer-supreme-theme-0.2.1.vsix`.
   - **Command Line:**
     ```bash
     code --install-extension sorcerer-supreme-theme-0.2.1.vsix
     ```
     *(Use `cursor` or `code-insiders` instead of `code` if installing into Cursor or VS Code Insiders.)*
3. After installing, press `Cmd+K Cmd+T` / `Ctrl+K Ctrl+T` to choose **Sorcerer Supreme — Astral Sanctum (Dark)** or **Sorcerer Supreme — Kamar-Taj Parchment (Light)**, or run `Sorcerer Supreme: Open Sanctum Portal` from the Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`).

## Included Features

### 1. Two Full Color Themes (546 Workbench & Editor Tokens Each)
- **Sorcerer Supreme — Astral Sanctum (Dark):** Deep Astral Void (`#0e0d1a`) chrome, Sanctum Slate (`#161526`) editor canvas, Elevated Slate (`#1c1930`) active tabs/widgets, Eldritch Gold (`#e2b252`) accents, Agamotto Emerald (`#5ad7af`) strings/links, Cloak Crimson (`#9e2a2d`) badges, and Dark Dimension Violet (`#673081`) selections.
- **Sorcerer Supreme — Kamar-Taj Parchment (Light):** Warm vellum chrome (`#ebe1cc`), sunlit Kamar-Taj parchment editor (`#f6efe0`), illuminated scroll widgets (`#fffaf0`), deep Astral Ink (`#1a162b`) text, Eldritch Amber (`#a86408`), Agamotto Jade (`#0e7a5d`), and Cloak Crimson (`#9e2a2d`).

Every visual area is customized: Title Bar, Command Center, Activity Bar, Side Bar, Sticky Scroll, Breadcrumbs, Tabs, Hover Widgets, Suggest/Autocomplete, Peek View, Bracket Pair Colorization, Diff & Merge Editors, Integrated Terminal ANSI Palette, Status Bar states, Notifications, Settings UI, Git/SCM Graph, Testing, Chat/Inline Chat, and Notebooks.

### 2. Mystic Gradient SVG File Icon Pack

![Mystic Gradient SVG Icon Pack](assets/preview-icons.png)

- **37 custom gradient-shaded SVG icons** (`icons/sorcerer-supreme-icon-theme.json` + `icons/svg/`):
  - **Seal of the Vishanti** root folder
  - **Eldritch Gold** & **Agamotto** themed folders (`src`, `themes`, `assets`, `scripts`, `tests`)
  - **Eye of Agamotto** icons for `json` / `package.json` / config files
  - **Eldritch Mandala** icons for `.gitignore`, `.env`, and lockfiles
  - Gradient-badged icons for TypeScript, TSX, JavaScript, JSX, Python, HTML, CSS/SCSS, Markdown, YAML/TOML, Shell, Rust, Go, Java, C/C++, SQL, Docker, Images, and Tests.

### 3. Sanctum Portal, Status Bar Switcher & Smooth Motion Preset
- **Status Bar (`Sanctum`)**: Quick-access launcher for the **Sanctum Sanctorum Portal** (`Sorcerer Supreme: Open Sanctum Portal`).
- **60fps Animated Sanctum Portal Webview**: Live rotating Eldritch Mandala & cosmic embers canvas with one-click switching between Dark mode, Light mode, Mystic Icons, and Smooth Motion settings.
- **Command Palette Commands**:
  - `Sorcerer Supreme: Open Sanctum Portal (Live Preview & FX)`
  - `Sorcerer Supreme: Toggle Dark / Light Theme`
  - `Sorcerer Supreme: Apply Recommended Motion, Hover & Navigation Settings` *(enables phase cursor blinking, smooth caret animation, smooth editor/list/terminal scrolling, sticky scroll, breadcrumbs, and active bracket guides)*
  - `Sorcerer Supreme: Activate Sorcerer Supreme Mystic Icons`
  - `Sorcerer Supreme: Copy Animated Gradient CSS Path (for Custom CSS Loader)`

### 4. Optional Animated & Gradient Workbench CSS (`assets/sorcerer-supreme-fx.css`)
VS Code's native theme `.json` schema supports solid/alpha hex colors only (gradients and keyframe animations are not supported natively in `colors`). For full **animated gradient active tabs, glowing Eldritch cursor halo, smooth hover lift on activity icons/lists, and blurred hover popups** across VS Code's actual chrome:

1. Install the **Custom CSS and JS Loader** extension in VS Code.
2. Run `Sorcerer Supreme: Copy Animated Gradient CSS Path` from the Command Palette.
3. Add the copied `file://...` URI to `"vscode_custom_css.imports"` in `settings.json` and run **Enable Custom CSS and JS**.

## Repository Structure

```text
sorcerer-supreme-vscode-theme/
├── .vscode/
│   └── launch.json                              # Press F5 to launch Extension Development Host
├── assets/
│   ├── icon.png                                 # Extension icon (256x256)
│   ├── preview-banner.png                       # Dark & Light theme showcase banner
│   ├── preview-icons.png                        # Mystic SVG Icon Pack preview grid
│   └── sorcerer-supreme-fx.css                  # Optional animated gradients & hover FX CSS
├── icons/
│   ├── sorcerer-supreme-icon-theme.json         # Mystic SVG File Icon Theme
│   └── svg/                                     # 37 gradient SVG icons
├── scripts/
│   ├── build_themes.py                          # Generates Dark & Light color themes
│   └── build_icons.py                           # Generates gradient SVG icons & manifest
├── src/
│   └── extension.js                             # Sanctum Portal, commands & status bar
├── themes/
│   ├── sorcerer-supreme-dark-color-theme.json   # Astral Sanctum (Dark)
│   └── sorcerer-supreme-light-color-theme.json  # Kamar-Taj Parchment (Light)
├── package.json
├── LICENSE
└── README.md
```

## Preview & Development

1. Clone this repository and open it in VS Code:
   ```bash
   git clone https://github.com/azhar22k/sorcerer-supreme-vscode-theme.git
   cd sorcerer-supreme-vscode-theme
   code .
   ```
2. Press **F5** to launch an **Extension Development Host** window.
3. Run `Sorcerer Supreme: Open Sanctum Portal` from the Command Palette (`Cmd+Shift+P`), or pick a theme via `Cmd+K Cmd+T`.

## Regenerating Themes or Icons

```bash
python3 scripts/build_themes.py
python3 scripts/build_icons.py
```

## License

See [LICENSE](LICENSE). This is an unofficial fan-inspired theme project; Doctor Strange, Sorcerer Supreme, and related names are trademarks of Marvel Characters, Inc.
