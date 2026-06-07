#!/usr/bin/env python3

import argparse
from features.read_files import reader
from features.count_log_level import count_logs
from features.filter_logs import log_filter
from features.most_common import most_common
from features.export import export_logs

parser = argparse.ArgumentParser(description="This one just reads a txt file line by line")
parser.add_argument("-f", type=str, help="Pass the file you want to be read line by line", required=True)
parser.add_argument("--level", type=str, help="Filter prefered level of error. Values include (ERROR, WARNING, INFO)", required=False)
parser.add_argument("--from", dest="from_date", help="Logs that appear from date. Format: YY-MM-DD HH:MM:00", required=False)
parser.add_argument("--to", help="Logs that appear until. Format: YY-MM-DD HH:MM:00", required=False)
parser.add_argument("-export", help="Exports the results to a csv file. \n  Value: File to receive the results. If the file doesn't exist, it will be created in the current directory", required=False)
args = parser.parse_args()

filePath = args.f
severity = args.level
start_date= args.from_date
end_date = args.to
export_dest=args.export



logs = reader(filePath)
logs = log_filter(logs,severity, start_date, end_date)

def run_log_analyze():
        print("Starting Log analyzer....")
        
        results= {
            "total_logs": len(logs),
            "levels": count_logs(logs),
            "most_common_error":most_common(logs),
            "failure_timestamps":", ".join([log["timestamp"] for log in log_filter(logs, "ERROR")])     
        }
        print(
        f"""
Total logs:          {results["total_logs"]}
Errors:              {results['levels']["Errors"]}
Warnings:            {results['levels']["Warnings"]}
Info:                {results['levels']["Info"]}
Most frequent error: {results["most_common_error"]}
===========================================================
Failure timestamps:  {"\n"+results['failure_timestamps']}
        """
        )

        if export_dest:
                export_logs(results, export_dest)


if __name__ == "__main__":
    run_log_analyze()