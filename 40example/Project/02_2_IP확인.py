import requests
import re
# python -m pip install requests 설치

req = requests.get("http://checkip.dyndns.org", timeout=5)
result = re.search(r'IP Address: (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', req.text)

if result:
    print("외부 IP 주소 : ", result[1])
else:
    print("IP 주소를 찾지 못했습니다.")
import socket    
in_addr = socket.gethostbyname(socket.gethostname())

print("IP 주소 : ", in_addr)
#======================================
in_addr1 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
in_addr1.connect(("www.google.com",443))
print("내부 IP 주소 : ", in_addr1.getsockname()[0])