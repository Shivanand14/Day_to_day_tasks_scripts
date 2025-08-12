#CI/CD Pipeline Trigger Check

#!/usr/bin/env python3
import requests, os

#CI_API_ENDPOINT="https://ci.example.com/trigger"
API = os.getenv('CI_API_ENDPOINT')
TOKEN = os.getenv('CI_TOKEN')

resp = requests.post(API, headers={'Authorization' : f"Bearer {TOKEN}"})
print(f"Triggered CI/CD: ", resp.status_code)



#Cron (daily at 3 AM):
#0 3 * * * CI_API_ENDPOINT="https://ci.example.com/trigger" CI_TOKEN="TOKEN" /usr/bin/python3 /path/to/trigger_pipeli
