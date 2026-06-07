import requests
import time

def retry(request, retries:int):
    result=request

    if request.status_code >= 400:   
            while retries > 0 and result.status_code >= 400:
                try:
                    result = requests.get(request.url, timeout=5)
                except:
                    pass
                retries -= 1
                if retries > 0 and result.status_code >= 400:
                    time.sleep(1)

    return result        
    
            

def send_request(url:str):
    try:
        send = requests.get(url, timeout=5)
        res = retry(send, 1)
        return {"url": url, "status_code": res.status_code, "res_time": round(res.elapsed.total_seconds()*1000)}
    except Exception as e:
        if isinstance(e, requests.exceptions.ConnectionError):
           raise ConnectionError("Please check your internet connection, or the server URLs you provided")           
        else:
            return {"url": url, "timeout": True}

    

    

