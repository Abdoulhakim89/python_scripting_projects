
def count_logs(log_list: list):
    def sieve(log, match):
        return log["level"] == match
    
    errors = len([log for log in log_list if sieve(log,"ERROR") ])
    warnings = len([log for log in log_list if sieve(log,"WARNING") ])
    info = len([log for log in log_list if sieve(log,"INFO") ])
    return {
        "Errors": errors,
        "Warnings":warnings,
        "Info":info
    }
    
