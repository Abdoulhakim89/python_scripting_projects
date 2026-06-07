import datetime

def log_filter(logs, level:None, start_stamp=None, end_stamp=None):

    if level is not None:
        if end_stamp is None:
            end_stamp = datetime.datetime.now().replace(microsecond=0)

        if start_stamp is None:
            start_stamp = datetime.datetime(1000, 1, 1)    

        if not isinstance(start_stamp, datetime.datetime): 
            start_stamp = datetime.datetime.strptime(start_stamp, "%Y-%m-%d %H:%M:%S")
        
        if not isinstance(end_stamp, datetime.datetime): 
            end_stamp = datetime.datetime.strptime(end_stamp, "%Y-%m-%d %H:%M:%S")

        def filterer(log:dict):
            stamp= datetime.datetime.strptime(log["timestamp"], "%Y-%m-%d %H:%M:%S")
            return log["level"] == level and stamp >= start_stamp and stamp <= end_stamp
        
        return [log for log in logs if filterer(log)]
    else: return logs
    

# <class 'datetime.datetime'>