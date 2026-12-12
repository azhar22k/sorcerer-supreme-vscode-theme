#!/usr/bin/env python3
"""Generate gradient SVG file & folder icons and icons/sorcerer-supreme-icon-theme.json."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS_DIR = ROOT / "icons"
SVG_DIR = ICONS_DIR / "svg"


def svg_wrap(defs: str, body: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">\n'
        f"  <defs>\n{defs}\n  </defs>\n"
        f"{body}\n"
        "</svg>\n"
    )


def make_folder_svg(id_name: str, c1: str, c2: str, accent: str, opened: bool = False, emblem: str = "") -> str:
    defs = (
        f'    <linearGradient id="{id_name}-grad" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{c1}"/>\n'
        f'      <stop offset="100%" stop-color="{c2}"/>\n'
        f"    </linearGradient>"
    )
    if opened:
        body = (
            f'  <path d="M3 6.5A2 2 0 0 1 5 4.5h4.2l1.8 2H19a2 2 0 0 1 2 2v1.5H4.8L3 17V6.5Z" fill="{c2}" stroke="#0e0d1a" stroke-width="0.9"/>\n'
            f'  <path d="M2.6 10h17.8a1.2 1.2 0 0 1 1.15 1.5l-1.9 6.7a2 2 0 0 1-1.92 1.45H4.3a1.5 1.5 0 0 1-1.45-1.88L4.6 10Z" fill="url(#{id_name}-grad)" stroke="#0e0d1a" stroke-width="0.9"/>\n'
            f'  <circle cx="15.5" cy="14.8" r="2.6" fill="none" stroke="{accent}" stroke-width="1.1"/>\n'
            f'  <circle cx="15.5" cy="14.8" r="0.9" fill="{accent}"/>'
        )
    else:
        body = (
            f'  <path d="M3 6.5A2 2 0 0 1 5 4.5h4.3l1.7 2H19a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-11Z" fill="url(#{id_name}-grad)" stroke="#0e0d1a" stroke-width="0.9"/>\n'
            f'  <path d="M3.5 8.5h17" stroke="{accent}" stroke-opacity="0.45" stroke-width="0.8"/>\n'
            f"{emblem}"
        )
    return svg_wrap(defs, body)


def make_root_folder_svg(opened: bool = False) -> str:
    """Sanctum Sanctorum Seal of the Vishanti root folder."""
    defs = (
        '    <radialGradient id="sanctum-glow" cx="50%" cy="50%" r="60%">\n'
        '      <stop offset="0%" stop-color="#f5cb73"/>\n'
        '      <stop offset="55%" stop-color="#e2b252"/>\n'
        '      <stop offset="100%" stop-color="#9e2a2d"/>\n'
        "    </radialGradient>"
    )
    ring_r = "4.2" if opened else "3.8"
    body = (
        '  <path d="M3 6.5A2 2 0 0 1 5 4.5h4.2l1.8 2H19a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-11Z" fill="#1c1930" stroke="#e2b252" stroke-width="1.1"/>\n'
        f'  <circle cx="14.5" cy="13.2" r="{ring_r}" fill="url(#sanctum-glow)" fill-opacity="0.22" stroke="#e2b252" stroke-width="1.1"/>\n'
        '  <path d="M14.5 9.8 L17.3 15.1 L11.7 15.1 Z" fill="none" stroke="#5ad7af" stroke-width="1"/>\n'
        '  <circle cx="14.5" cy="13.2" r="1.1" fill="#5ad7af"/>'
    )
    return svg_wrap(defs, body)


def make_badge_file_svg(
    id_name: str,
    c1: str,
    c2: str,
    label: str,
    text_color: str = "#0e0d1a",
    glyph: str = "",
) -> str:
    defs = (
        f'    <linearGradient id="{id_name}-grad" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{c1}"/>\n'
        f'      <stop offset="100%" stop-color="{c2}"/>\n'
        f"    </linearGradient>\n"
        f'    <linearGradient id="{id_name}-page" x1="0%" y1="0%" x2="0%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="#25213e"/>\n'
        f'      <stop offset="100%" stop-color="#141224"/>\n'
        f"    </linearGradient>"
    )
    font_size = "5.3" if len(label) <= 2 else ("4.5" if len(label) == 3 else "3.9")
    body = (
        f'  <path d="M5 2.8h9l4.5 4.5v13.9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V3.8a1 1 0 0 1 1-1Z" fill="url(#{id_name}-page)" stroke="#3d3566" stroke-width="0.9"/>\n'
        f'  <path d="M14 2.8v4.5h4.5" fill="none" stroke="#e2b252" stroke-opacity="0.7" stroke-width="0.9"/>\n'
        f"{glyph}\n"
        f'  <rect x="6" y="13.2" width="12" height="6.8" rx="1.8" fill="url(#{id_name}-grad)" stroke="#0e0d1a" stroke-width="0.7"/>\n'
        f'  <text x="12" y="18.1" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-weight="800" font-size="{font_size}" fill="{text_color}">{label}</text>'
    )
    return svg_wrap(defs, body)


def make_eye_agamotto_svg() -> str:
    """Eye of Agamotto icon for JSON / config / settings files."""
    defs = (
        '    <radialGradient id="eye-grad" cx="50%" cy="50%" r="55%">\n'
        '      <stop offset="0%" stop-color="#8df2da"/>\n'
        '      <stop offset="55%" stop-color="#5ad7af"/>\n'
        '      <stop offset="100%" stop-color="#0e7a5d"/>\n'
        "    </radialGradient>\n"
        '    <linearGradient id="eye-rim" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        '      <stop offset="0%" stop-color="#f5cb73"/>\n'
        '      <stop offset="100%" stop-color="#b87614"/>\n'
        "    </linearGradient>"
    )
    body = (
        '  <path d="M5 2.8h9l4.5 4.5v13.9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V3.8a1 1 0 0 1 1-1Z" fill="#161526" stroke="url(#eye-rim)" stroke-width="1"/>\n'
        '  <path d="M14 2.8v4.5h4.5" fill="none" stroke="url(#eye-rim)" stroke-width="0.9"/>\n'
        '  <path d="M6.2 14c1.6-2.7 3.7-4 5.8-4s4.2 1.3 5.8 4c-1.6 2.7-3.7 4-5.8 4s-4.2-1.3-5.8-4Z" fill="#0e0d1a" stroke="url(#eye-rim)" stroke-width="1.2"/>\n'
        '  <circle cx="12" cy="14" r="2.4" fill="url(#eye-grad)"/>\n'
        '  <ellipse cx="12" cy="14" rx="0.7" ry="1.8" fill="#0e0d1a"/>'
    )
    return svg_wrap(defs, body)


def make_mandala_svg(id_name: str, c1: str, c2: str, ring: str) -> str:
    """Eldritch Mandala SVG for special files (lock, env, git, docker)."""
    defs = (
        f'    <linearGradient id="{id_name}-g" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{c1}"/>\n'
        f'      <stop offset="100%" stop-color="{c2}"/>\n'
        f"    </linearGradient>"
    )
    body = (
        f'  <circle cx="12" cy="12" r="8.6" fill="#141224" stroke="url(#{id_name}-g)" stroke-width="1.4"/>\n'
        f'  <rect x="7.4" y="7.4" width="9.2" height="9.2" transform="rotate(45 12 12)" fill="none" stroke="{ring}" stroke-width="1.1"/>\n'
        f'  <rect x="7.4" y="7.4" width="9.2" height="9.2" fill="none" stroke="url(#{id_name}-g)" stroke-width="1.1"/>\n'
        f'  <circle cx="12" cy="12" r="2.1" fill="url(#{id_name}-g)"/>'
    )
    return svg_wrap(defs, body)


def main() -> None:
    SVG_DIR.mkdir(parents=True, exist_ok=True)

    # Default & Root Folders
    folder_specs = {
        "folder-closed": ("#e2b252", "#b87a1c", "#f6e8c6", False, '  <circle cx="15.8" cy="14.2" r="2.1" fill="none" stroke="#0e0d1a" stroke-opacity="0.55" stroke-width="1"/>'),
        "folder-open": ("#f5cb73", "#c98b24", "#0e0d1a", True, ""),
        "folder-src": ("#5ad7af", "#168064", "#f6e8c6", False, '  <circle cx="15.8" cy="14.2" r="2" fill="#0e0d1a" fill-opacity="0.45"/>'),
        "folder-src-open": ("#7ce8c5", "#1f9c7a", "#0e0d1a", True, ""),
        "folder-themes": ("#b882e0", "#673081", "#f6e8c6", False, '  <circle cx="15.8" cy="14.2" r="2" fill="#e2b252"/>'),
        "folder-themes-open": ("#d0a5f0", "#7c3b9c", "#e2b252", True, ""),
        "folder-assets": ("#d44d52", "#9e2a2d", "#f6e8c6", False, '  <polygon points="15.8,11.8 18,15.8 13.6,15.8" fill="#e2b252"/>'),
        "folder-assets-open": ("#eb6f74", "#9e2a2d", "#e2b252", True, ""),
        "folder-scripts": ("#7aa2f7", "#3d5fa8", "#f6e8c6", False, '  <path d="M14.2 12.6l2.6 1.6-2.6 1.6" fill="none" stroke="#f6e8c6" stroke-width="1.2"/>'),
        "folder-scripts-open": ("#9ab8ff", "#4d73c4", "#0e0d1a", True, ""),
        "folder-tests": ("#5ad7af", "#673081", "#f6e8c6", False, '  <path d="M14 14.3l1.3 1.3 2.7-2.8" fill="none" stroke="#f6e8c6" stroke-width="1.3"/>'),
        "folder-tests-open": ("#7ce8c5", "#8142a1", "#0e0d1a", True, ""),
    }
    for name, args in folder_specs.items():
        (SVG_DIR / f"{name}.svg").write_text(make_folder_svg(name, *args), encoding="utf-8")

    (SVG_DIR / "folder-root.svg").write_text(make_root_folder_svg(False), encoding="utf-8")
    (SVG_DIR / "folder-root-open.svg").write_text(make_root_folder_svg(True), encoding="utf-8")

    # Default file icon (Astral scroll)
    default_file = svg_wrap(
        '    <linearGradient id="scroll-g" x1="0%" y1="0%" x2="100%" y2="100%">\n'
        '      <stop offset="0%" stop-color="#2a2545"/>\n'
        '      <stop offset="100%" stop-color="#141224"/>\n'
        "    </linearGradient>",
        '  <path d="M5 2.8h9l4.5 4.5v13.9a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V3.8a1 1 0 0 1 1-1Z" fill="url(#scroll-g)" stroke="#9aa3a7" stroke-width="0.9"/>\n'
        '  <path d="M14 2.8v4.5h4.5" fill="none" stroke="#e2b252" stroke-width="0.9"/>\n'
        '  <path d="M7.5 11.5h9M7.5 14.5h9M7.5 17.5h6" stroke="#d6dcdf" stroke-opacity="0.55" stroke-width="1.2" stroke-linecap="round"/>',
    )
    (SVG_DIR / "file-default.svg").write_text(default_file, encoding="utf-8")

    # Special Mystic Icons
    (SVG_DIR / "file-eye.svg").write_text(make_eye_agamotto_svg(), encoding="utf-8")
    (SVG_DIR / "file-git.svg").write_text(make_mandala_svg("git", "#eb6f74", "#9e2a2d", "#e2b252"), encoding="utf-8")
    (SVG_DIR / "file-env.svg").write_text(make_mandala_svg("env", "#f5cb73", "#b87a1c", "#5ad7af"), encoding="utf-8")
    (SVG_DIR / "file-lock.svg").write_text(make_mandala_svg("lock", "#c494e8", "#673081", "#e2b252"), encoding="utf-8")

    # Language & Format Badge Icons with Gradients
    badge_specs = {
        "file-ts": ("#7aa2f7", "#3b66c4", "TS", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2.2" fill="none" stroke="#7aa2f7" stroke-opacity="0.7" stroke-width="1"/>'),
        "file-tsx": ("#7aa2f7", "#5ad7af", "TSX", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2.2" fill="none" stroke="#5ad7af" stroke-opacity="0.8" stroke-width="1"/>'),
        "file-js": ("#f5cb73", "#c98b24", "JS", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2.2" fill="none" stroke="#e2b252" stroke-opacity="0.8" stroke-width="1"/>'),
        "file-jsx": ("#f5cb73", "#5ad7af", "JSX", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2.2" fill="none" stroke="#5ad7af" stroke-opacity="0.8" stroke-width="1"/>'),
        "file-py": ("#5ad7af", "#e2b252", "PY", "#0e0d1a", '  <path d="M7.5 8.5c1.5-2 3.5-2 5 0" fill="none" stroke="#5ad7af" stroke-width="1.2"/>'),
        "file-html": ("#eb6f74", "#9e2a2d", "HTML", "#fffaf0", '  <path d="M7.5 8.2l1.6-1.6M11.2 8.2l-1.6-1.6" stroke="#eb6f74" stroke-width="1.1"/>'),
        "file-css": ("#c494e8", "#673081", "CSS", "#fffaf0", '  <circle cx="9.2" cy="8.2" r="2" fill="none" stroke="#c494e8" stroke-width="1.1"/>'),
        "file-md": ("#e2b252", "#9e2a2d", "MD", "#fffaf0", '  <path d="M7.5 8.5h6" stroke="#e2b252" stroke-width="1.2"/>'),
        "file-yaml": ("#b882e0", "#673081", "YML", "#fffaf0", '  <path d="M7.5 7.5h4M8.5 9.8h4" stroke="#b882e0" stroke-width="1.1"/>'),
        "file-sh": ("#7ce8c5", "#0e7a5d", "SH", "#0e0d1a", '  <path d="M7.5 7.2l2.2 1.6-2.2 1.6" fill="none" stroke="#5ad7af" stroke-width="1.2"/>'),
        "file-rs": ("#e89852", "#9e2a2d", "RS", "#fffaf0", '  <circle cx="9.2" cy="8.2" r="2.1" fill="none" stroke="#e89852" stroke-width="1.1"/>'),
        "file-go": ("#6ce5c8", "#2d7a9c", "GO", "#0e0d1a", '  <path d="M7.5 8.2h4.5" stroke="#6ce5c8" stroke-width="1.2"/>'),
        "file-java": ("#eb6f74", "#e2b252", "JAVA", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2" fill="none" stroke="#eb6f74" stroke-width="1.1"/>'),
        "file-c": ("#9ab8ff", "#4d73c4", "C++", "#0e0d1a", '  <circle cx="9.2" cy="8.2" r="2" fill="none" stroke="#9ab8ff" stroke-width="1.1"/>'),
        "file-sql": ("#f5cb73", "#5ad7af", "SQL", "#0e0d1a", '  <ellipse cx="9.2" cy="8.2" rx="2.4" ry="1.3" fill="none" stroke="#e2b252" stroke-width="1.1"/>'),
        "file-img": ("#e2b252", "#673081", "IMG", "#fffaf0", '  <circle cx="10.8" cy="7.4" r="1.1" fill="#e2b252"/><path d="M6.8 11l2.4-2.4 2.4 2.4" fill="none" stroke="#5ad7af" stroke-width="1.1"/>'),
        "file-docker": ("#7aa2f7", "#5ad7af", "DCK", "#0e0d1a", '  <rect x="7" y="7" width="2" height="2" fill="#7aa2f7"/><rect x="9.6" y="7" width="2" height="2" fill="#5ad7af"/>'),
        "file-test": ("#5ad7af", "#673081", "TST", "#fffaf0", '  <path d="M7.4 8.5l1.3 1.3 2.5-2.6" fill="none" stroke="#5ad7af" stroke-width="1.2"/>'),
    }
    for name, args in badge_specs.items():
        (SVG_DIR / f"{name}.svg").write_text(make_badge_file_svg(name, *args), encoding="utf-8")

    # Build iconDefinitions & theme mapping
    all_svgs = sorted(p.stem for p in SVG_DIR.glob("*.svg"))
    icon_definitions = {name: {"iconPath": f"./svg/{name}.svg"} for name in all_svgs}

    icon_theme = {
        "iconDefinitions": icon_definitions,
        "folder": "folder-closed",
        "folderExpanded": "folder-open",
        "rootFolder": "folder-root",
        "rootFolderExpanded": "folder-root-open",
        "file": "file-default",
        "folderNames": {
            "src": "folder-src",
            "source": "folder-src",
            "lib": "folder-src",
            "app": "folder-src",
            "themes": "folder-themes",
            "theme": "folder-themes",
            "styles": "folder-themes",
            "icons": "folder-themes",
            "assets": "folder-assets",
            "images": "folder-assets",
            "img": "folder-assets",
            "media": "folder-assets",
            "scripts": "folder-scripts",
            "bin": "folder-scripts",
            "tools": "folder-scripts",
            "test": "folder-tests",
            "tests": "folder-tests",
            "__tests__": "folder-tests",
            "spec": "folder-tests",
        },
        "folderNamesExpanded": {
            "src": "folder-src-open",
            "source": "folder-src-open",
            "lib": "folder-src-open",
            "app": "folder-src-open",
            "themes": "folder-themes-open",
            "theme": "folder-themes-open",
            "styles": "folder-themes-open",
            "icons": "folder-themes-open",
            "assets": "folder-assets-open",
            "images": "folder-assets-open",
            "img": "folder-assets-open",
            "media": "folder-assets-open",
            "scripts": "folder-scripts-open",
            "bin": "folder-scripts-open",
            "tools": "folder-scripts-open",
            "test": "folder-tests-open",
            "tests": "folder-tests-open",
            "__tests__": "folder-tests-open",
            "spec": "folder-tests-open",
        },
        "fileExtensions": {
            "ts": "file-ts",
            "mts": "file-ts",
            "cts": "file-ts",
            "tsx": "file-tsx",
            "js": "file-js",
            "mjs": "file-js",
            "cjs": "file-js",
            "jsx": "file-jsx",
            "py": "file-py",
            "pyi": "file-py",
            "ipynb": "file-py",
            "json": "file-eye",
            "jsonc": "file-eye",
            "json5": "file-eye",
            "html": "file-html",
            "htm": "file-html",
            "xml": "file-html",
            "css": "file-css",
            "scss": "file-css",
            "sass": "file-css",
            "less": "file-css",
            "md": "file-md",
            "mdx": "file-md",
            "txt": "file-md",
            "yaml": "file-yaml",
            "yml": "file-yaml",
            "toml": "file-yaml",
            "ini": "file-yaml",
            "sh": "file-sh",
            "bash": "file-sh",
            "zsh": "file-sh",
            "fish": "file-sh",
            "rs": "file-rs",
            "go": "file-go",
            "java": "file-java",
            "kt": "file-java",
            "c": "file-c",
            "h": "file-c",
            "cpp": "file-c",
            "hpp": "file-c",
            "cc": "file-c",
            "sql": "file-sql",
            "sqlite": "file-sql",
            "db": "file-sql",
            "graphql": "file-sql",
            "gql": "file-sql",
            "png": "file-img",
            "jpg": "file-img",
            "jpeg": "file-img",
            "gif": "file-img",
            "webp": "file-img",
            "svg": "file-img",
            "ico": "file-img",
            "env": "file-env",
            "lock": "file-lock",
            "test.ts": "file-test",
            "test.tsx": "file-test",
            "test.js": "file-test",
            "test.jsx": "file-test",
            "spec.ts": "file-test",
            "spec.js": "file-test",
            "test.py": "file-test",
        },
        "fileNames": {
            ".gitignore": "file-git",
            ".gitattributes": "file-git",
            ".gitmodules": "file-git",
            ".env": "file-env",
            ".env.local": "file-env",
            ".env.development": "file-env",
            ".env.production": "file-env",
            "package.json": "file-eye",
            "package-lock.json": "file-lock",
            "yarn.lock": "file-lock",
            "pnpm-lock.yaml": "file-lock",
            "dockerfile": "file-docker",
            "docker-compose.yml": "file-docker",
            "docker-compose.yaml": "file-docker",
            ".dockerignore": "file-docker",
            "license": "file-md",
            "readme.md": "file-md",
        },
        "languageIds": {
            "typescript": "file-ts",
            "typescriptreact": "file-tsx",
            "javascript": "file-js",
            "javascriptreact": "file-jsx",
            "python": "file-py",
            "json": "file-eye",
            "jsonc": "file-eye",
            "html": "file-html",
            "css": "file-css",
            "scss": "file-css",
            "markdown": "file-md",
            "yaml": "file-yaml",
            "shellscript": "file-sh",
            "rust": "file-rs",
            "go": "file-go",
            "java": "file-java",
            "cpp": "file-c",
            "c": "file-c",
            "sql": "file-sql",
            "dockerfile": "file-docker",
        },
        "hidesExplorerArrows": False,
    }

    (ICONS_DIR / "sorcerer-supreme-icon-theme.json").write_text(
        json.dumps(icon_theme, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Generated {len(all_svgs)} gradient SVG icons and icon theme manifest.")


if __name__ == "__main__":
    main()

