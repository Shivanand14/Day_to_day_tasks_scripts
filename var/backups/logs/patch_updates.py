#Security Patch Updates

#!/usr/bin/env python3

import subprocess

subprocess.run(['apt' , 'update'], check=True)
subprocess.run(['apt', '-y', 'upgread'], check=True)


#Cron (weekly on Sunday at 3 AM):

#0 3 * * 0 /usr/bin/python3 /path/to/patch_updates.py