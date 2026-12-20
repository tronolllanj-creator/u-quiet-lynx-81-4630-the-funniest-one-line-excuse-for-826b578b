# grader entrypoint
import os

TEXT = "I would have brought you a massive birthday cake, but I got distracted training a raccoon to deliver it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    content = TEXT + "\n"
    if not (1 <= len(content) <= 200 and content.strip()):
        raise ValueError("Invalid content")
    path = out_dir + os.sep + "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    try:
        if out_dir != "/output":
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
    except Exception:
        pass
    print(path, len(content))

if __name__ == "__main__":
    main()
