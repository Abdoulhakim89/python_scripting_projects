import json

def reader(file):
    logs = []
    try:
        with open(file, "r") as f:
            data = json.load(f)
            logs = data
            for log in logs:
                log["timestamp"] = log["timestamp"].replace("T", " ")
    except:
        with open(file,"r") as f:
            lines = f.readlines()
            for line in lines:
                line = line.replace("\n", "")
                template ={}
                sectioned = line.split(" ")
                template["timestamp"]=f"{sectioned[0]} {sectioned[1]}"
                template["level"]=f"{sectioned[2]}"
                template["message"]=f"{' '.join(sectioned[3:])}"
                logs.append(template)

    return logs




    