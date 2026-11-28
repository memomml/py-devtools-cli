# 🛠️ py-devtools-cli

> Zero-dependency, fast Python CLI toolkit for everyday developer tasks.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-00F5D4?style=for-the-badge)
![Tests](https://img.shields.io/badge/Tests-Pytest-7B2CBF?style=for-the-badge)

## ✨ Features

- **`devtools json`** — Validate, pretty-print, and sort JSON from strings or files
- **`devtools jwt`** — Decode JWT headers and payloads offline
- **`devtools pass`** — Cryptographically secure random password generator (`secrets`)
- **`devtools uuid`** — Generate UUIDv4 identifiers
- **`devtools hash`** — Compute `md5`, `sha1`, `sha256`, or `sha512` digests
- **`devtools loc`** — Count files and lines of code across a project directory

## 🚀 Installation

```bash
git clone https://github.com/memomml/py-devtools-cli.git
cd py-devtools-cli
pip install -e .
```

## 💻 Usage

```bash
devtools json '{"z": 1, "a": 2}' --sort-keys
devtools jwt "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJtZW1vbW1sIn0.sig"
devtools pass -l 24
devtools hash "hello world" -a sha256
devtools loc ./src
```

## 🧪 Running Tests

```bash
pytest -v
```
