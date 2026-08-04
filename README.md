# url-log-filter

A simple Python tool with a Tkinter GUI that scans large log/text files for user-provided keywords (e.g. URLs) and exports matching lines into separate output files — using multithreading for fast processing.

## Features

- 🖱️ Simple GUI — no command-line arguments needed
- 🔍 Search for multiple keywords/URLs at once (comma-separated)
- ⚡ Multithreaded processing for faster results on large files
- 📁 Automatically creates one output file per keyword, named after the keyword
- 🧹 Safe filename sanitization (handles `://`, `/`, `:`, etc.)

## How It Works

1. Run the script.
2. Select the input log/text file you want to search.
3. Enter the keywords or URLs you want to search for, separated by commas.
4. The tool scans the file and writes all matching lines for each keyword into a separate `.txt` file, saved in the same folder as the input file.

## Requirements

- Python 3.x
- Tkinter (included with most Python installations)

No external dependencies — uses only the Python standard library.

## Usage

```bash
python url_log_filter.py
```

1. A file picker will open — choose the log/text file to search.
2. A dialog box will appear — enter your keywords, separated by commas (e.g. `example.com, test.org, 192.168.1.1`).
3. Wait for processing to finish. Output files will appear in the same folder as your input file.

## Output

For each keyword, a file is created with the sanitized keyword as its name. For example, searching for `https://example.com/path` creates:

```
https___example.com_path.txt
```

Each output file contains every line from the original file that includes that keyword.

## Example

Input file (`server.log`):
```
2026-01-01 10:00:01 GET https://example.com/home 200
2026-01-01 10:00:02 GET https://test.org/api 404
2026-01-01 10:00:03 GET https://example.com/about 200
```

Searching for `example.com` produces `example.com.txt`:
```
2026-01-01 10:00:01 GET https://example.com/home 200
2026-01-01 10:00:03 GET https://example.com/about 200
```

## License

MIT — feel free to use, modify, and share.
