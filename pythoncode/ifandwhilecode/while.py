# while True:
#     name = input("Enter your name: ")
#     if name == "exit":
#         print("Exiting the program.")
#         break
# #     print(f"Hello, {name}!")

# i =0 
# while i < 5:
#     print(f"i is {i}")
#     i += 1

# while <condition> :   # if the condition is true it will go inside the loop else come out 
#     code to execute or to do 

# while True: 
#    code to execute or to do
#   if <some condition>:
#      break

# import subprocess
# import time
# n = 10
# while n > 0:
#     subprocess.run(["netstat", "-nr"])
#     n -= 1
#     time.sleep(5)
#     print("--Waiting for 5 seconds")  


# passwd = "security@123"
# attempt = 0
# while attempt < 3:
#     user_input = input("Enter the password: ")
#     if user_input == passwd:
#         print("Access granted.")
#         break
#     else:
#         attempt += 1
#         print(f"Incorrect password. You have {3 - attempt} attempts left.")

alerts = ["Disk space low", "High CPU usage", "Memory leak detected"]
while alerts:
    current_alert = alerts.pop(0)  # Remove and get the first alert
    print(f"Processing alert: {current_alert}")
    if current_alert == "High CPU usage":
        print("Taking action: Restarting services...")
        # Simulate action taken
    elif current_alert == "Disk space low":
        print("Taking action: Cleaning up disk space...")
        # Simulate action taken
    elif current_alert == "Memory leak detected":
        print("Taking action: Investigating memory usage...")
        # Simulate action taken
print("All alerts have been processed.")







    