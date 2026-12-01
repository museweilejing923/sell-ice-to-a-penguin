"""Sell ice to a penguin in one line: clear ice as a seal alarm."""
import os, sys
ENTRY = "Our ice is crystal-clear, so you will see the leopard seal coming through it long before it sees you: safety you can stand on."
MAX_LEN = 199
SUBJECT_WORDS = ("ice", "leopard seal")
CLOSING = "stand on."
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    if line.strip() == "": reject("pitch is blank")
    if len(line) > MAX_LEN: reject(f"pitch runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("pitch carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("pitch is not encodable as UTF-8")
def validate_subject(line):
    for word in SUBJECT_WORDS:
        if word not in line: reject(f"pitch must keep the word {word}")
def validate_punchline(line):
    if "crystal-clear" not in line: reject("pitch must sell the clear ice")
    if not line.endswith(CLOSING): reject(f"pitch must land on {CLOSING}")
def check_entry(line):
    validate_shape(line); validate_subject(line); validate_punchline(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path)
    confirm(path)
if __name__ == "__main__":
    main()
