import argparse
import hashlib
from pathlib import Path

CHUNK_SIZE = 4096
SUPPORTED_ALGORITHMS = ("sha256", "sha1")


def hash_file(path: str | Path, algorithm: str = "sha256") -> str | None:
    """Read a file in chunks and return its hex digest, or None if unreadable."""
    algo = algorithm.lower()
    if algo not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported algorithm '{algorithm}'. Choose from: {', '.join(SUPPORTED_ALGORITHMS)}")

    hasher = hashlib.new(algo)
    try:
        with open(path, "rb") as f:
            while chunk := f.read(CHUNK_SIZE):
                hasher.update(chunk)
        return hasher.hexdigest()
    except (FileNotFoundError, PermissionError, IsADirectoryError, OSError) as exc:
        print(f"[ERROR] Could not read '{path}': {exc}")
        return None


def hash_directory(folder: str | Path, algorithm: str = "sha256") -> dict[str, str | None]:
    """Hash every regular file in the given directory."""
    folder_path = Path(folder)
    if not folder_path.is_dir():
        print(f"[ERROR] '{folder}' is not a valid directory.")
        return {}

    results: dict[str, str | None] = {}
    for entry in sorted(folder_path.iterdir()):
        if entry.is_file():
            digest = hash_file(entry, algorithm=algorithm)
            results[entry.name] = digest
            if digest is not None:
                print(f"{digest}  {entry.name}")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compute cryptographic hashes for files in a folder."
    )
    parser.add_argument(
        "folder",
        nargs="?",
        default="test_folder",
        help="Path to the folder to hash (default: test_folder)",
    )
    parser.add_argument(
        "--algo",
        choices=SUPPORTED_ALGORITHMS,
        default="sha256",
        help="Hash algorithm to use (default: sha256)",
    )
    args = parser.parse_args()

    print(f"Hashing files in '{args.folder}' using {args.algo.upper()}:\n")
    hash_directory(args.folder, algorithm=args.algo)


if __name__ == "__main__":
    main()
