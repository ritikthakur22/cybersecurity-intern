# FileWatch: File Integrity Monitor (Week 1)

A Python script that calculates cryptographic hashes (SHA-256 by default, with an optional SHA-1 mode) for files in a local test folder, demonstrating how even a single-character change produces a completely different hash.

## Legal & Ethical Note

> **Important:** Scanning or attacking systems you do not own or have written permission to test is illegal, and this tool only monitors your own test folder.

## Features

- Reads files in binary mode (`rb`) in 4096-byte chunks so large files use minimal memory.
- Computes SHA-256 hashes (or SHA-1 via `--algo sha1`) for every file in `test_folder/`.
- Handles missing, directory, or unreadable files gracefully without crashing.

## Usage

Run with the default `test_folder` and `sha256`:

```bash
python3 file_hasher.py
```

Specify a custom folder or choose SHA-1:

```bash
python3 file_hasher.py test_folder --algo sha1
```

Compare against Linux `sha256sum`:

```bash
sha256sum test_folder/*
```

## Why SHA-256 is Preferred Over SHA-1

SHA-1 produces a 160-bit digest and is cryptographically broken: practical collision attacks (such as the 2017 SHAttered attack) have demonstrated that two different files can be crafted to produce the exact same SHA-1 hash. SHA-256 belongs to the SHA-2 family, produces a 256-bit digest, and has no known practical collision attacks, making it the standard choice for file integrity verification.
