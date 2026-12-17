# FileWatch — File Integrity Monitor

A lightweight Python CLI tool that computes cryptographic file hashes (`SHA-256` by default, with an optional `SHA-1` mode) to verify file integrity and demonstrate how even a single-character change produces a completely different digest.

> **Week 1 Milestone** — SkillMe Remote Cybersecurity Internship

---

## Legal & Ethical Note

> **Important:** Scanning or attacking systems you do not own or have written permission to test is illegal, and this tool only monitors your own test folder.

---

## Features

- **Memory-efficient chunked reading** — Opens files in binary mode (`rb`) and reads in `4096`-byte chunks so large files can be hashed with minimal RAM.
- **Algorithm selection** — Uses `SHA-256` by default, with `--algo sha1` available for comparison.
- **Graceful error handling** — Catches `FileNotFoundError`, `PermissionError`, `IsADirectoryError`, and `OSError` without crashing.
- **Deterministic output** — Sorts files alphabetically and formats output like `sha256sum` for easy comparison.

---

## Project Structure

```text
.
├── file_hasher.py      # Main hashing script (hash_file, hash_directory, CLI)
├── test_folder/        # Sample text files for integrity testing
│   ├── file1.txt
│   ├── file2.txt
│   ├── file3.txt
│   ├── file4.txt
│   ├── file5.txt
│   └── file6.txt
├── ss1.png             # Code & workspace screenshots
├── ss2.png
├── ss3.png             # Terminal output screenshot
└── README.md
```

---

## Usage

Run with the default `test_folder` and `SHA-256`:

```bash
python3 file_hasher.py
```

Specify a custom folder or switch to `SHA-1`:

```bash
python3 file_hasher.py test_folder --algo sha1
```

Cross-check against Linux `sha256sum` (or `certutil -hashfile <file> SHA256` on Windows):

```bash
sha256sum test_folder/*
```

### Example Output

```text
Hashing files in 'test_folder' using SHA256:

0416b5ba54ceab731520b72fea5d280f53cdaa8ff3e167c165ff8fbe39559807  file1.txt
ce53da0c6fe774e5cb4aa96ad75ad5d815a8501850dc9de455a783ff9a606376  file2.txt
61436ec078f3073eab97c4d31b5c11d334ef67de6648de34c0a2060602c2a746  file3.txt
3116817d72a5bd935be76d0f19669bf90248fb41fe5b5537b686245c09cf099e  file4.txt
e04eda9623e090af76b7aecb5316708c3afd7d618b4029328ce1090bf6a88587  file5.txt
8a58810de24c4ec22e5a848ce2008fb79622bfd1f0ed07f96b41371e25845aa0  file6.txt
```

![Terminal output showing SHA-256 hashes](ss3.png)

---

## Why SHA-256 is Preferred Over SHA-1

| Property | SHA-1 | SHA-256 |
| :--- | :--- | :--- |
| **Digest Size** | 160-bit (40 hex chars) | 256-bit (64 hex chars) |
| **Collision Resistance** | Broken (e.g., 2017 SHAttered attack) | Strong (no known practical collisions) |
| **Recommended For** | Legacy compatibility only | File integrity & security verification |

SHA-1 is cryptographically broken because attackers have demonstrated practical collision attacks where two different files produce the exact same SHA-1 hash. SHA-256 belongs to the SHA-2 family, provides a 256-bit digest, and remains the standard choice for file integrity verification.
