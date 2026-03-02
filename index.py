import time
from pathlib import Path

def init():
  delete_old_files(retrievedata())

def retrievedata():
  desktop = Path.home() / "Desktop"
  files = [file for file in desktop.iterdir() if file.is_file()]
  result = []
  for file in files:
      if deletable_file_data(file):
          result.append(file)
  return result

def deletable_file_data(filename):
  valid_extensions = ['.txt', '.docx', '.pdf', '.jpg', '.png']
  file_extension = Path(filename).suffix
  return file_extension in valid_extensions

def delete_old_files(files):
  now = time.time()
  days_30_in_seconds = 30 * 24 * 60 * 60

  for file in files:
    last_accessed = file.stat().st_atime
    time_since_access = now - last_accessed

    if time_since_access > days_30_in_seconds:
      file.unlink()

init()