from features.check_server import send_request

def format_res(result: dict):
    if "timeout" in result:
        res= {
            "service":result["url"].split("//")[1],
            "status":"TIMEOUT"
        }
        print(f"\033[1m\033[31m{res['service']}  -{res["status"]}",end="\n" +"--"*40 +"\n")
        return res
    else:
        status_code, res_time = result["status_code"], result["res_time"]
        res={
            "service":result["url"].split("//")[1],
            "status": f"OK ({status_code})" if status_code < 400 else f"DOWN ({status_code})",
            "speed": f"{res_time}ms [Slow]" if res_time > 500 and status_code < 400 else f"{res_time}ms",    
        }
        print(f"{"\033[1m\033[31m" if status_code >= 400 else"\033[92m"}{res['service']}  -{res['status']}  {"-->"+ res['speed'] if status_code < 400 else ""}", end="\n" +"--"*40 +"\n")
        return res


