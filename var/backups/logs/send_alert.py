#Alerting & Reporting

#!/usr/bin/env python3

import smtplib
from email.mime.text import MIMEText


MSG = "Sample alert."
SENDER = "noreply@domain.com"
TO = "admin@domain.com"

m = MIMEText(MSG)
m['Subject'] = "DevOps Alert"
m['From'] = SENDER
m['To'] = TO

with smtplib.SMTP('localhost') as s:
    s.send_message(m)


#Cron (daily at 7 AM):

#0 7 * * * /usr/bin/python3 /path/to/send_alert.py