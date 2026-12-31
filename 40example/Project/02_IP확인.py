import socket
in_addr = socket.gethostbyname(socket.gethostname())

print("IP 주소 : ", in_addr)
#======================================
in_addr1 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
in_addr1.connect(("www.google.com",443))
print("IP 주소 : ", in_addr1.getsockname()[0])
