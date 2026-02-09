import subprocess

branch_name = "feature-branch"

def run_git(cmd):
    subprocess.run(cmd, check=True)

try:
    # Check existing branches
    result = subprocess.check_output(["git", "branch"]).decode()

    if branch_name in result:
        print("Branch already exists. Switching to it...")
        run_git(["git", "checkout", branch_name])
    else:
        print("Creating new branch...")
        run_git(["git", "checkout", "-b", branch_name])

    # Create file in feature branch
    with open("feature.txt", "w") as f:
        f.write("This file was created in feature branch.")

    run_git(["git", "add", "."])
    run_git(["git", "commit", "-m", "Feature branch commit"])

    # Switch back to master
    run_git(["git", "checkout", "master"])

    # Merge branch
    run_git(["git", "merge", branch_name])

    print("Branching and merging completed successfully!")

except Exception as e:
    print("Error:", e)
