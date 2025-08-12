#SSL Certificate Monitoring

#!/usr/bin/env python3

import socket, ssl, datetime

DOMAINS = ['example.com']

for d in DOMAINS:

    ctx = ssl.create_default_context()
    with ctx.wrap_socket(socket.socket(), server_hostname=d) as s:
        s.settimeout(5)
        s.connect((d,443))
    exp = datetime.datetime.strptime(s.getpeercert()['notAfter'], "%b %d %H:%M:%S %Y %Z")
    days = (exp.datetime-datetime.utcnow().days)
    if days <15:
        print(f"WARNING: {d} cert expires in {days} days")



#Cron (daily at 4 AM):
#0 4 * * * /usr/bin/python3 /path/to/check_ssl.py


    
