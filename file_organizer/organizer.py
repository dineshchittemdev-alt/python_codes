import os

def main():
    folder = input("Directory to organize: ").strip()
    if not os.path.isdir(folder):
        print("Invalid directory")
        return
    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)
        if os.path.isfile(path):
            ext = os.path.splitext(filename)[1].lstrip(".") or "no_ext"
            target_dir = os.path.join(folder, ext)
            os.makedirs(target_dir, exist_ok=True)
            os.rename(path, os.path.join(target_dir, filename))
    print("Files organized by extension.")

if __name__ == "__main__":
    main()
