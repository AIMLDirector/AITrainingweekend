# blacklist_ip = [ "192.168.1.100", "192.168.2.50"]

# user_login_ip = input("Enter your login IP address: ")  

# if user_login_ip in blacklist_ip:
#     print("Access denied. Your IP address is blacklisted.")
#     exit()
# else:
#     print("Access granted. Welcome!")


import socket

hostname = socket.gethostname()
ports = [80,22,443, 3306]

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5)  # Set a timeout for the connection attempt

    result = sock.connect_ex((hostname, port))
    print(result)
    if result == 0:
        print(f"Port {port} is open on {hostname}.")
    else:
        print(f"Port {port} is closed on {hostname}.")

    sock.close()

#oneliner validation 
import socket
print("port is open" if socket.socket().connect_ex("127.0.0.1", 22) == 0 else "port is closed")



