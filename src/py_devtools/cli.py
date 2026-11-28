"""Zero-dependency developer CLI utilities."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import secrets
import string
import sys
import uuid
from pathlib import Path
from typing import Any


def decode_jwt_payload(token: str) -> dict[str, Any]:
    """Decode a JWT header and payload without verifying the signature."""
    parts = token.strip().split(".")
    if len(parts) < 2:
        raise ValueError("Invalid JWT format: expected at least 2 dot-separated segments.")

    def _b64_decode(segment: str) -> dict[str, Any]:
        padded = segment + "=" * (-len(segment) % 4)
        raw = base64.urlsafe_b64decode(padded.encode("ascii"))
        return json.loads(raw.decode("utf-8"))

    return {
        "header": _b64_decode(parts[0]),
        "payload": _b64_decode(parts[1]),
    }


def format_json(raw: str, indent: int = 2, sort_keys: bool = False) -> str:
    """Validate and pretty-print a JSON string."""
    parsed = json.loads(raw)
    return json.dumps(parsed, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def generate_password(length: int = 20, symbols: bool = True) -> str:
    """Generate a cryptographically secure random password."""
    if length < 4:
        raise ValueError("Password length must be at least 4.")
    alphabet = string.ascii_letters + string.digits
    if symbols:
        alphabet += "!@#$%^&*()-_=+[]"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def compute_hash(text: str, algorithm: str = "sha256") -> str:
    """Compute a cryptographic hash hex digest for the given text."""
    algo = algorithm.lower()
    if algo not in {"md5", "sha1", "sha256", "sha512"}:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}")
    hasher = hashlib.new(algo)
    hasher.update(text.encode("utf-8"))
    return hasher.hexdigest()


def count_loc(root: Path, extensions: set[str] | None = None) -> dict[str, int]:
    """Count files and non-empty lines of code under a directory."""
    if not root.exists():
        raise FileNotFoundError(f"Path not found: {root}")
    allowed = extensions or {".py", ".js", ".ts", ".java", ".html", ".css", ".md"}
    stats = {"files": 0, "lines": 0, "non_empty_lines": 0}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part.startswith(".") or part in {"node_modules", "__pycache__", "venv"} for part in path.parts):
            continue
        if path.suffix.lower() not in allowed:
            continue
        stats["files"] += 1
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        stats["lines"] += len(lines)
        stats["non_empty_lines"] += sum(1 for line in lines if line.strip())
    return stats


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="devtools", description="Developer productivity CLI toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    p_json = sub.add_parser("json", help="Format and validate JSON")
    p_json.add_argument("input", help="JSON string or path to .json file")
    p_json.add_argument("--sort-keys", action="store_true")

    p_jwt = sub.add_parser("jwt", help="Decode JWT header and payload")
    p_jwt.add_argument("token", help="JWT token string")

    p_pw = sub.add_parser("pass", help="Generate a secure random password")
    p_pw.add_argument("-l", "--length", type=int, default=20)
    p_pw.add_argument("--no-symbols", action="store_true")

    sub.add_parser("uuid", help="Generate a UUIDv4")

    p_hash = sub.add_parser("hash", help="Hash a string")
    p_hash.add_argument("text", help="Text to hash")
    p_hash.add_argument("-a", "--algo", default="sha256", choices=["md5", "sha1", "sha256", "sha512"])

    p_loc = sub.add_parser("loc", help="Count lines of code in a directory")
    p_loc.add_argument("path", nargs="?", default=".")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "json":
        candidate = Path(args.input)
        raw = candidate.read_text(encoding="utf-8") if candidate.is_file() else args.input
        print(format_json(raw, sort_keys=args.sort_keys))
    elif args.command == "jwt":
        print(json.dumps(decode_jwt_payload(args.token), indent=2))
    elif args.command == "pass":
        print(generate_password(length=args.length, symbols=not args.no_symbols))
    elif args.command == "uuid":
        print(str(uuid.uuid4()))
    elif args.command == "hash":
        print(compute_hash(args.text, algorithm=args.algo))
    elif args.command == "loc":
        print(json.dumps(count_loc(Path(args.path)), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
