# SERVER HEALTH CHECKER

## Setup

This tool will check for servers that are up or not and provide the status of each server.
The servers can be provided through environment variables or a JSON config file. An email address 
to receive a message when any server fails is required. 

Run: ```pip install -r requirements.txt``` To install the required packages (Make sure you run in a virtual environment.)
Run: ```python main.py -m [receiver's email address]```

Before running, make sure you set the environment variable of the sender's email as well as the password to you email providing service as follows

```smtpPs=[your password]```
```sender_email=[email address sending the emails on failure]```




