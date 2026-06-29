<![CDATA[<p align="center">
  <img src="https://img.shields.io/badge/python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/platform-windows%20%7C%20linux-brightgreen?style=for-the-badge" />
  <img src="https://img.shields.io/badge/license-MIT-purple?style=for-the-badge" />
</p>

<h1 align="center">Discord Token Extractor</h1>

<p align="center">
  <b>Fast & lightweight tool to extract Discord tokens from combo lists.</b><br>
  Parses <code>mail:pass:token</code> and <code>mail:pass:token:mailpass</code> formats with a clean terminal UI.
</p>

---

## Preview

<p align="center">
  <img src="preview/screenshot.png" alt="Discord Token Extractor Preview" />
</p>

---

## Features

- Extracts tokens from `mail:pass:token` and `mail:pass:token:mailpass` combo formats
- Saves extracted tokens to `success.txt`
- Colored terminal output with real-time logging
- Cyan-to-blue gradient ASCII banner
- Timestamp-tagged log levels (`INF`, `COP`, `DBG`)
- Lightweight — no heavy dependencies

---

## Supported Formats

| Format | Example |
|---|---|
| `mail:pass:token` | `user@mail.com:pass123:OTk1NzA4NjQ...` |
| `mail:pass:token:mailpass` | `user@mail.com:pass123:OTk1NzA4NjQ...:mailpass456` |

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/Discord-Token-Extractor.git
cd Discord-Token-Extractor
pip install pystyle
```

---

## Usage

1. Place your combo list in `tokens.txt` (one per line)
2. Run the extractor:

```bash
python main.py
```

3. Extracted tokens are saved to `success.txt`

---

## File Structure

```
Discord-Token-Extractor/
├── main.py          # Main extractor script
├── tokens.txt       # Input file (your combos)
├── success.txt      # Output file (extracted tokens)
├── requirements.txt # Python dependencies
└── README.md
```

---

## Requirements

- Python 3.8+
- [pystyle](https://pypi.org/project/pystyle/)

---

## Disclaimer

This tool is provided for **educational purposes only**. Use responsibly and in compliance with Discord's Terms of Service. The developer is not responsible for any misuse.

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/YOUR_USERNAME">@zrxay</a>
</p>
]]>
