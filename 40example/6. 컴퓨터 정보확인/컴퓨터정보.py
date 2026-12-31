# cpu 속도, 무리코어수, 메모리, 디스크, 네트워크 정보확인
# python -m pip install psutil
import psutil

cpu=psutil.cpu_freq()
print("CPU 속도:", cpu.current, "MHz")

cpu_core=psutil.cpu_count(logical=False)
print("CPU 물리코어 수:", cpu_core) 

memory=psutil.virtual_memory()
print("메모리 총 용량:", memory.total, "바이트")    

disk=psutil.disk_usage('/')
print("디스크 총 용량:", disk.total, "바이트")  

disk2=psutil.disk_partitions()
print("디스크 파티션 정보:", disk2) 

net = psutil.net_io_counters()
print("네트워크 전송량:", net.bytes_sent, "바이트") 