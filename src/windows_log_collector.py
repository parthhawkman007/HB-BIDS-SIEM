import subprocess

def collect_logs():
    logs = subprocess.check_output(
        "wevtutil qe Security /c:20 /f:text",
        shell=True
    ).decode(errors="ignore")

    with open("data/windows_logs.txt", "w") as f:
        f.write(logs)

    print("🪟 Windows logs collected.")

if __name__ == "__main__":
    collect_logs()
