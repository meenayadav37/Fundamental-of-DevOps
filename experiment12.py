import subprocess
import os

# ---------- Function to run git commands ----------
def run_git(command):
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError:
        print("Git command failed:", command)


# ---------- Check if repository has changes ----------
def has_changes():
    status = subprocess.check_output(
        ["git", "status", "--porcelain"]
    ).decode().strip()
    return len(status) > 0


# ---------- Check branch exists ----------
def branch_exists(branch_name):
    branches = subprocess.check_output(
        ["git", "branch"]
    ).decode()
    return branch_name in branches


print("\nSimulating multiple contributors...\n")

# ---------- Create shared file ----------
with open("shared_file.txt", "w") as f:
    f.write("Initial content\n")

# ---------- Initial Commit ----------
print("Creating initial commit...")

if has_changes():
    run_git(["git", "add", "."])
    run_git(["git", "commit", "-m", "Initial commit"])
else:
    print("Nothing to commit.")

# ---------- Contributor 1 ----------
print("\nCreating contributor1 branch...")

if branch_exists("contributor1"):
    run_git(["git", "checkout", "contributor1"])
else:
    run_git(["git", "checkout", "-b", "contributor1"])

with open("shared_file.txt", "w") as f:
    f.write("Change made by Contributor 1\n")

if has_changes():
    run_git(["git", "add", "."])
    run_git(["git", "commit", "-m", "Contributor 1 update"])


# ---------- Contributor 2 ----------
print("\nCreating contributor2 branch...")

run_git(["git", "checkout", "master"])

if branch_exists("contributor2"):
    run_git(["git", "checkout", "contributor2"])
else:
    run_git(["git", "checkout", "-b", "contributor2"])

with open("shared_file.txt", "w") as f:
    f.write("Change made by Contributor 2\n")

if has_changes():
    run_git(["git", "add", "."])
    run_git(["git", "commit", "-m", "Contributor 2 update"])


# ---------- Merge contributor1 ----------
print("\nMerging contributor1 into master...")
run_git(["git", "checkout", "master"])
run_git(["git", "merge", "contributor1"])


# ---------- Merge contributor2 (Conflict Expected) ----------
print("\nMerging contributor2 into master...")

try:
    subprocess.run(["git", "merge", "contributor2"], check=True)
except subprocess.CalledProcessError:
    print("Merge conflict detected!")

    # Auto resolve conflict
    print("Resolving conflict automatically...")

    with open("shared_file.txt", "w") as f:
        f.write("Conflict resolved automatically.\n")

    run_git(["git", "add", "."])
    run_git(["git", "commit", "-m", "Merge conflict resolved"])


print("\n✅ Branch merging and conflict resolution completed successfully!")