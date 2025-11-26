with open("app_log.txt","w") as f:
    f.write("INFO: User 'Bob' logged in at 2023-10-27 10:05:12\n")

with open("app_log.txt","a") as f:
    f.write("WARNING: Failed login attempt from user 'Eve' from IP 192.168.1.10\n")
    f.write("ERROR: Database connection lost")

with open("app_log.txt") as f:
    print(f.read())
