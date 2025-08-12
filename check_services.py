#Service Health Checks

#!/usr/bin/env python3
import subprocess

SERVICES = ['nginex', 'dcoker']

for svc in SERVICES:
 
 res = subprocess.run(['systemctl', 'isactive' , svc])
if res.stdout.decode().strip() != 'active':
 print (f"ERROR: {svc} is not running")


#Cron (every 5 min):

#*/5 * * * * /usr/bin/python3 /path/to/check_services.py