from concurrent.futures import ThreadPoolExecutor
from features.check_server import send_request
from features.format_res import format_res

def send_single(url):
    res = send_request(url)
    return format_res(res)

def check_all(servers: list):
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(send_single, servers))
    return results




