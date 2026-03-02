# Desktop File Cleaner

Automatically deletes old files (`.txt`, `.docx`, `.pdf`, `.jpg`, `.png`) from your Desktop that haven't been accessed in 30+ days.

> **Warning:** Files are permanently deleted (bypasses Recycle Bin). Make sure you're okay with this before setting it up.

## Requirements

- Python 3.6+

## Setup on Windows (Task Scheduler)

1. Clone or download this repository to a folder on your machine (e.g., `C:\Tools\desktop-cleaner`).

2. Press `Win + R`, type `taskschd.msc`, and press Enter to open Task Scheduler.

3. In the right panel, click **Create Basic Task**.

4. Give it a name (e.g., `Desktop File Cleaner`) and click **Next**.

5. Select **When I log on** and click **Next**.

6. Select **Start a program** and click **Next**.

7. Fill in the fields:
   - **Program/script:** `pythonw`
   - **Add arguments:** `"C:\path\to\index.py"` (replace with the actual path to `index.py`)
   - **Start in:** `C:\path\to\` (the folder containing `index.py`)

   > `pythonw` runs the script without opening a console window. If it doesn't work, use `python` instead.

8. Click **Finish**.

### Verify it works

1. In Task Scheduler, find your task under **Task Scheduler Library**.
2. Right-click it and select **Run**.
3. Check your Desktop — any matching files older than 30 days should be deleted.

### Remove it

1. Open Task Scheduler.
2. Find the task under **Task Scheduler Library**.
3. Right-click it and select **Delete**.
