import csv


def export_logs(output:dict, filePath):
    
    headers =["metric", "value"]
    data = [
        {"metric":"total_logs", "value": output["total_logs"]},
        {"metric":"errors", "value":output["levels"]["Errors"]},
        {"metric":"warnings", "value":output["levels"]["Warnings"]},
        {"metric":"info", "value":output["levels"]["Info"]},
        {"metric":"most_common_error", "value":output["most_common_error"]},
    ]
    try:
        with open(filePath, "a",newline="") as file:
            writer= csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)
    
    except:
        print("Error writing to the file")