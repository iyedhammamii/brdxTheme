<p align="center">
  <img src="../brdx-banner.svg" alt="brdx, a calm dark theme for VS Code" width="100%">
</p>

<p align="center">
  A minimal dark theme for VS Code with calm blue-grey panels, plain white code and a few clear accent colors.
</p>

<p align="center">
  <a href="#preview">Preview</a> ·
  <a href="#variants">Variants</a> ·
  <a href="#palette">Palette</a> ·
  <a href="#installation">Installation</a> ·
  <a href="#font">Font</a> ·
  <a href="#license">License</a>
</p>

---

## Why brdx

- **Quiet code.** Variables, function names and symbols stay plain white, so color only marks what matters.
- **One surface.** The editor, side bars and terminal share one deep background, set in a soft blue-grey frame.
- **Folder tabs.** The open tab flows straight into your code.
- **Clear selection.** The selected file gets a blue tint and a thin outline.
- **True terminal colors.** Red looks red, green looks green and yellow looks yellow.

## Preview

### brdx Teal

<p align="center">
  <img src="screenshots/teal.png" alt="A Python function in brdx Teal, with teal built-in types and white function calls" width="700">
</p>

### brdx Mono

<p align="center">
  <img src="screenshots/mono.png" alt="A Python function in brdx Mono, with white built-in types and function calls" width="700">
</p>

### brdx Vivid

<p align="center">
  <img src="screenshots/vivid.png" alt="A Python function in brdx Vivid, with teal built-in types and yellow function calls" width="700">
</p>

### Full window

<p align="center">
  <img src="screenshots/WINDOW.png" alt="The full VS Code window in brdx Vivid" width="100%">
</p>

## Variants

| Theme | Built-in types such as `str` and `int` | Function calls |
|---|---|---|
| **brdx Teal** | Teal, so types stand out | White |
| **brdx Mono** | White, for the calmest look | White |
| **brdx Vivid** | Teal | Warm yellow, along with built-in exceptions |

Everything else is identical.

## Palette

### Code

| Color | Hex | Used for |
|---|---|---|
| White | `#d6dee6` | Variables, function definitions and symbols, plus calls in Teal and Mono |
| Blue | `#5494fb` | Keywords, tags and keys |
| Green | `#aad94c` | Strings and docstrings |
| Orange | `#ff8f40` | Numbers, `None`, `True` and `False` |
| Pink | `#da70d6` | Decorators, escapes and placeholders |
| Teal | `#93e2c8` | `self`, `cls`, `this`, regular expressions and, in Teal and Vivid, built-in types |
| Yellow | `#ffcb6b` | Function calls and built-in exceptions in Vivid |
| Grey | `#7c8188` | Comments, in italics |

### Window

| Color | Hex | Used for |
|---|---|---|
| Background | `#10141a` | Editor, side bars and terminal |
| Frame | `#161c26` | Top bar, status bar and gaps between panels |
| Tab row | `#252e3d` | Behind the editor tabs |
| Selection | `#1f2a3d` | Selected files and rows |
| Outline | `#4d6a9f` | Around the selected file |

## Installation

You need [Node.js](https://nodejs.org) to build the package.

```bash
git clone https://github.com/iyedhammamii/brdxTheme.git
cd brdxTheme
npx @vscode/vsce package --allow-missing-repository
code --install-extension brdx-theme-1.0.0.vsix
```

Then press `Ctrl+K Ctrl+T` (`Cmd+K Cmd+T` on macOS) and choose **brdx Teal**, **brdx Mono** or **brdx Vivid**.

> brdx is designed for the current VS Code layout with its default tab style. Older versions may look different.

## Font

brdx uses [Fira Code](https://github.com/tonsky/FiraCode) at size 13 as its default editor font. The extension doesn't include the font, so install it on your computer first. Without it, VS Code falls back to Consolas or another monospace font.

- The defaults apply while brdx is installed and enabled, even if another theme is selected.
- Your own `editor.fontFamily` and `editor.fontSize` settings always take priority.
- To use Fira Code ligatures, add `"editor.fontLigatures": true` to your `settings.json`.

## License

[MIT](../LICENSE.md)

<p align="center">
  <img src="../brdx-logo.svg" alt="brdx logo" width="72">
</p>
