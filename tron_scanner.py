import os

keyword = input("Keyword to search: ").strip()
folder = input("Folder to scan (press Enter for current folder): ").strip()

if not folder:
    folder = "."

print(f"\nScanning folder: {os.path.abspath(folder)}")
print(f"Searching for: {keyword}\n")

matches = 0

for root, dirs, files in os.walk(folder):
    for name in files:
        path = os.path.join(root, name)

        try:
            with open(path, "r", errors="ignore") as f:
                for i, line in enumerate(f, start=1):
                    if keyword.lower() in line.lower():
                        print(f"{path} | line {i}: {line.strip()}")
                        matches += 1
        except:
            pass

print(f"\nScan complete. Matches found: {matches}")

