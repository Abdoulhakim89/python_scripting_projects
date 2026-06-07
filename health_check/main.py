#!/usr/bin/env python3

import argparse
from features.load_servers import reader
from features.check_all_servers import check_all
from features.send_mail import send_mail


parser = argparse.ArgumentParser(description="Check server health with a list of servers in JSON config, or environment variables")

parser.add_argument("--file",help="Add a JSON config file containing the list of servers to check", required=False)
parser.add_argument("-m",help="Email address you'd like to receive health check message when servers fail", required=True)
args = parser.parse_args()

file_path = args.file
receiver_mail = args.m

def main_runner():
    server_list = reader(file_path)
    stats = check_all(server_list)

    failures = [server["service"] for server in stats if not "OK" in server["status"]]
    if len(failures) > 0:
        send_mail(receiver_mail,failures)

    print ("\033[0m"+"="*45 +"\n")
    print(f"\033[1m Failed services: {', '.join(failures) if len(failures) > 0 else 'None'} \n")

if __name__ == "__main__":
    main_runner()
