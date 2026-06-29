# KANISHK — Discord Token Extractor

Fast & lightweight tool to extract Discord tokens from combo lists. Parses `mail:pass:token` and `mail:pass:token:mailpass` formats with real-time colored terminal logging and saves clean tokens to `success.txt`.

## Preview

<p align="center">
  <img src="preview/screenshot.png" alt="Discord Token Extractor Preview" />
</p>

## Features

### Token Extraction
- Parses `mail:pass:token` format — extracts the 3rd field as the Discord token
- Parses `mail:pass:token:mailpass` format — extracts the 3rd field, ignores mail password
- Skips blank lines and malformed entries automatically
- Outputs clean tokens to `success.txt` (one per line)

### Real-Time Terminal UI
- Cyan-to-blue gradient ASCII art banner (powered by `pystyle`)
- Timestamped log output with colored tags:
  - `INF` (cyan) — Informational messages
  - `COP` (green) — Successful extractions
  - `DBG` (red) — Failed/malformed lines
- Line-by-line extraction with truncated token preview
- Final summary showing total extracted vs failed count

### Console Formatting
- ANSI 24-bit RGB color codes for rich terminal output
- Auto-clears console on launch for a clean start
- Works on Windows (CMD, PowerShell, Windows Terminal) and Linux

## Supported Formats

| Format | Example | Extracted Token |
|---|---|---|
| `mail:pass:token` | `user@mail.com:pass123:OTk1NzA4NjQ...` | `OTk1NzA4NjQ...` |
| `mail:pass:token:mailpass` | `user@mail.com:pass123:OTk1NzA4NjQ...:mailpass456` | `OTk1NzA4NjQ...` |

## Requirements

- Python 3.8+
- Windows / Linux
- [pystyle](https://pypi.org/project/pystyle/)

## Install Dependencies

```bash
pip install -r requirements.txt
```

## File Structure

```
Discord-Token-Extractor/
├── main.py              # Main extractor script
├── tokens.txt           # Input: combo list (mail:pass:token)
├── success.txt          # Output: extracted tokens
├── requirements.txt     # Python dependencies
├── preview/             # Screenshot for README
│   └── screenshot.png
├── .gitignore
└── README.md
```

## Usage

```bash
python main.py
```

### Flow

1. Place your combo list in `tokens.txt` (one entry per line)
2. Run `python main.py`
3. Tool clears console and displays gradient ASCII banner
4. Loads and counts all lines from `tokens.txt`
5. Iterates through each line, extracting the token (3rd colon-separated field)
6. Logs each extraction in real-time (`COP` for success, `DBG` for failed)
7. Writes all extracted tokens to `success.txt`
8. Displays final summary with total extracted and failed counts

## Input Format

Place your combos in `tokens.txt`, one per line:

```
user1@mail.com:password1:MTIzNDU2Nzg5.abc123.xyz789
user2@mail.com:password2:OTk1NzA4NjQ.def456.uvw012
user3@mail.com:password3:NzA4NjQ5NTk.ghi789.rst345:mailpassword
```

## Output

Tokens are saved to `success.txt`:

```
MTIzNDU2Nzg5.abc123.xyz789
OTk1NzA4NjQ.def456.uvw012
NzA4NjQ5NTk.ghi789.rst345
```

## Troubleshooting

| Issue | Fix |
|---|---|
| `tokens.txt not found` | Place `tokens.txt` in the same directory as `main.py` |
| No tokens extracted | Check your combo format — must have at least 3 colon-separated fields |
| Colors not showing | Use Windows Terminal or run `os.system("")` to enable ANSI (already included) |
| `ModuleNotFoundError: pystyle` | Run `pip install pystyle` |
| Empty `success.txt` | All lines may be malformed — check `DBG` logs for details |

## Disclaimer

This tool is provided for **educational purposes only**. Use responsibly and in compliance with Discord's Terms of Service. The developer is not responsible for any misuse.

## Credits

Developer: **@zrxay**
