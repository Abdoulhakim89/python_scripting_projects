def most_common(logs:list):
    newlogs = [log["message"] for log in logs if log["level"]=="ERROR"]
    return max(newlogs, key=newlogs.count, default="None")

