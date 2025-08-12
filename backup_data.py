#Backup Automation 

#!/usr/bin/env python3
import subprocess, datetime

SRC = '/data'
DST = 'backups/data'

today = datetime.date.today().strftime('%Y-%m-%d')
dst_Full = f"{DST}/{today}"
subprocess.run(['rsync', '-a', SRC, dst_Full])


#Cron (daily at 2 AM):


#0 2 * * * /usr/bin/python3 /path/to/backup_data.py
