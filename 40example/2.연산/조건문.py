a=1
b=1
if a==b:
    print("a와 b는 같다.")
if a!=b:
    print("a와 b는 다르다.")

if a==b:
    print("a와 b는 같다.")  
else:
    print("a와 b는 다르다.")
    
c=2
d=3
if a==b and c==d:
    print("a와 b는 같다. 그리고 c와 d도 같다.")
if a==b or c==d:
    print("a와 b는 같다. 또는 c와 d도 같다.")   
    
a_list=["안녕",1,2,"파이선"]
if "안녕" in a_list:
    print("a_list에 '안녕'이 있습니다.")
    
if "우리" not in a_list:
    print("a_list에 '우리'가 없습니다.")
    