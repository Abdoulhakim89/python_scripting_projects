import json
import os

def reader(file=None):
    if "SERVERS" in os.environ:
        servers = os.environ["SERVERS"].split(",")
        print("="*40)
        print(f"Loaded {len(servers)} servers from env. variables")
        print("="*40 + "\n")
        return servers

    if file and os.path.exists(file):
        with open(file, "r") as f:
            output = json.load(f)
            if "servers" in output and len(output["servers"])>0:
                print("="*40)
                print(f"Loaded {len(output["servers"])} servers from JSON config")
                print("="*40 + "\n")
                return output["servers"]
            else:
                raise ValueError("The provided json config file doesn't have the server key or the servers key value is empty")
    
    raise ValueError("Provide servers list in environment variables (string separated by commas) or a JSON config file with servers")
