import time
blocklist = set()

def monitoring_log():
    print("starting Soc log monitoring")
    
    while True:
        with open("security_soc.log", "r") as log_file:
            lines = log_file.readlines()
            for line in lines:
                if "failed login" in line:
                    ip_address = line.split()[-1]
                    blocklist.add(ip_address)
                    print(f"Detected failed login from {ip_address}. Added to blocklist.")

                elif "critical" in line:
                    print("Critical error detected! escalate to SOC team immediately.")
                    break
            else:
                    print("No issues detected in the log.")
            break

    print("Current blocklist:", blocklist)


monitoring_log()





                    
        