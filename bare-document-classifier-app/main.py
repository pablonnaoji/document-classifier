"""
Usage:
  python main.py classify <file>         Classify a single file
  python main.py classify <f1> <f2> ...  Classify multiple files
  python main.py review                  Start interactive review session
  python main.py list stored             Show all auto-stored results
  python main.py list queue              Show all items awaiting review
"""

import sys

import classifier
import extractor
import reviewer
import storage


def cmd_classify(files: list[str]) -> None:
    if not files:
        print("Error: provide at least one file path.", file=sys.stderr)
        sys.exit(1)

    for file_path in files:
        print(f"\nClassifying: {file_path}")
        try:
            text = extractor.extract_text(file_path)
        except (FileNotFoundError, ValueError, RuntimeError, ImportError) as exc:
            print(f"  [extraction error] {exc}", file=sys.stderr)
            continue

        if not text.strip():
            print("  [skipped] File appears to be empty.")
            continue

        try:
            result = classifier.classify(file_path, text)
        except (EnvironmentError, ValueError, RuntimeError) as exc:
            print(f"  [classification error] {exc}", file=sys.stderr)
            continue

        result = storage.route(result)
        _print_result(result)


def cmd_review() -> None:
    reviewer.run_review_session()


def cmd_list(target: str) -> None:
    if target == "stored":
        items = storage.load_stored()
        header = "Auto-stored results"
    elif target == "queue":
        items = storage.load_review_queue()
        header = "Review queue"
    else:
        print(f"Unknown list target '{target}'. Use 'stored' or 'queue'.", file=sys.stderr)
        sys.exit(1)

    print(f"\n{header}: {len(items)} item(s)")
    for item in items:
        print(
            f"  {item.get('file_path', '?'):<40} "
            f"type={item.get('doc_type', '?'):<12} "
            f"sensitivity={item.get('sensitivity', '?'):<12} "
            f"confidence={item.get('confidence', 0):.2f}"
        )


def _print_result(result) -> None:
    routed = result.routed_to or "unknown"
    icon = "✓" if routed == "stored" else "?"
    print(f"  {icon} type={result.doc_type}  sensitivity={result.sensitivity}  confidence={result.confidence:.2f}  -> {routed}")
    print(f"    {result.reasoning}")


def main() -> None:
    args = sys.argv[1:]

    if not args:
        print(__doc__)
        sys.exit(0)

    command = args[0].lower()

    if command == "classify":
        cmd_classify(args[1:])
    elif command == "review":
        cmd_review()
    elif command == "list":
        target = args[1] if len(args) > 1 else ""
        cmd_list(target)
    else:
        print(f"Unknown command '{command}'.\n{__doc__}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
