#Disk Space Monitoring

#!/usr/bin/env python3
import shutil

THRESH = 80
usage = shutil.disk_usage('/')
pct = (usage.used /usage.total) * 100
if pct > THRESH:
    print(f"WARNING: Disk usage at {pct:.1f}%")




#Cron (hourly):

#0 * * * * /usr/bin/python3 /path/to/monitor_disk.py
