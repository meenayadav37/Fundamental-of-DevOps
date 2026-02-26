import subprocess

# Function to execute git commands
def run_git(command):
    subprocess.run(command, check=True)

print("Simulating multiple contributors...\n")

# Step 1: Create initial file
with open("shared_file.txt", "w") as f:
    f.write("Original Content\n")

run_git(["git", "add", "."])
run_git(["git", "commit", "-m", "Initial commit"])

# Contributor 1 branch
print("Creating contributor1 branch...")
run_git(["git", "checkout", "-b", "contributor1"])

with open("shared_file.txt", "w") as f:
    f.write("Change made by Contributor 1\n")

run_git(["git", "commit", "-am", "Contributor 1 update"])

# Contributor 2 branch
print("Creating contributor2 branch...")
run_git(["git", "checkout", "master"])
run_git(["git", "checkout", "-b", "contributor2"])

with open("shared_file.txt", "w") as f:
    f.write("Change made by Contributor 2\n")

run_git(["git", "commit", "-am", "Contributor 2 update"])

# Merge contributor1
print("\nMerging contributor1 into master...")
run_git(["git", "checkout", "master"])
run_git(["git", "merge", "contributor1"])

# Merge contributor2 (conflict expected)
print("Merging contributor2 into master...")

try:
    run_git(["git", "merge", "contributor2"])
except subprocess.CalledProcessError:
    print("Merge conflict detected!")

    print("Resolving conflict automatically...")

    with open("shared_file.txt", "w") as f:
        f.write("Conflict resolved successfully.\n")

    run_git(["git", "add", "shared_file.txt"])
    run_git(["git", "commit", "-m", "Merge conflict resolved"])

print("\nBranch merging and conflict resolution completed!")