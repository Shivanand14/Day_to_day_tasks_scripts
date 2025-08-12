#1. Log Rotation & Archiving script


#!/usr/bin/env/python3
import os, shutil, datetime

LOG_DIR = 'var/log/myapp'
ARCHIVE_DIR = 'var/backups/logs'

today =datetime.date.today().strftime('%Y-%m-%d')
dst_dir= os.path.join(ARCHIVE_DIR,today)
os.makedirs(dst_dir, exist_ok=True)

for fname in os.listdir(LOG_DIR):
    src = os.path.join(LOG_DIR,fname)
    if os.path.isfile(src):
        shutil.move(src,dst_dir)
        open(src,'w').close()




#Cronjob (daily at 1 AM):

# 0 1 * * * /usr/bin/python3 /path/to/rotate_logs.py




