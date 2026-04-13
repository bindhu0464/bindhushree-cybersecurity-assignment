import socket
import time

target = input("Enter IP: ")
ports = [21, 22, 80, 443]

start = time.time()

with open("scan_results.txt", "w") as file:
    for port in ports:
        s = socket.socket()
        s.settimeout(1)
        result = s.connect_ex((target, port))

        if result == 0:
            file.write(f"Port {port}: OPEN\n")
            print(f"Port {port}: OPEN")
        else:
            file.write(f"Port {port}: CLOSED\n")

        s.close()

end = time.time()
print("Scan time:", end - start)

