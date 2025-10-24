import json
from lambda_function import lambda_handler

with open('test_event.json') as f:
    event = json.load(f)

resp = lambda_handler(event, None)
print(resp)
