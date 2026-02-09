import os
import time

file_to_track = "devops_lab/info.txt"
log_file = "devops_lab/change_log.txt"

# Check if log file exists, create if not
import os
import time

file_to_track = "devops_lab/info.txt"
log_file = "devops_lab/change_log.txt"

# Check if the file exists
if not os.path.exists(file_to_track):
    print(f"Error: {file_to_track} does not exist!")
    exit()

import os
import time

# Folder and files
folder = "devops_lab"
file_to_track = os.path.join(folder, "info.txt")
log_file = os.path.join(folder, "change_log.txt")

# Step 1: Create folder if it doesn't exist
if not os.path.exists(folder):
    os.mkdir(folder)

# Step 2: Create the file if it doesn't exist
if not os.path.exists(file_to_track):
    with open(file_to_track, "w") as f:
        f.write("This is a test file for tracking changes.\n")
    print(f"{file_to_track} created for tracking.")

# Step 3: Create log file if it doesn't exist
if not os.path.exists(log_file):
    open(log_file, "w").close()

# Step 4: Get the last modified time
last_modified = os.path.getmtime(file_to_track)

print("Tracking changes. Press Ctrl+C to stop.")

# Step 5: Start tracking changes
try:
    while True:
        current_modified = os.path.getmtime(file_to_track)
        if current_modified != last_modified:
            with open(log_file, "a") as log:
                log.write(f"File changed at {time.ctime(current_modified)}\n")
            print(f"Change detected at {time.ctime(current_modified)}")
            last_modified = current_modified
        time.sleep(5)  # Check every 5 seconds
except KeyboardInterrupt:
    print("Tracking stopped by user.")
