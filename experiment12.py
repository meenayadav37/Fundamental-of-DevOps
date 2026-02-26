import subprocess

def run_git_command(command):
    try:
        result = subprocess.check_output(command, text=True)
        return result
    except subprocess.CalledProcessError as e:
        return e.output

try:
    print("Checking repository status...\n")

    # Git status
    status = run_git_command(["git", "status"])
    print("GIT STATUS:\n")
    print(status)

    # Git pull
    print("\nPulling latest changes from remote...\n")
    pull = run_git_command(["git", "pull"])
    print(pull)

    # Verify latest commits
    print("\nLatest Commit Details:\n")
    log = run_git_command(["git", "log", "-1", "--oneline"])
    print(log)

    print("Git automation completed successfully!")

except Exception as e:
    print("Error:", e)