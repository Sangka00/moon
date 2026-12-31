# 함수는 코드가 모여 있는 하나의 단위
# 함수를 만들기 위해서는 def 이름:을 이용함

def func():
    print("안녕하세요.")
    
func()    

def funcMux(num1, num2):
    mux = num1 * num2
    return mux  
c = funcMux(10, 20)
print(c)    

# 여러개의 값 반환하는 경우
def funcMulti(num1, num2):
    mux = num1 * num2
    div = num1 / num2
    return mux, div

c, d = funcMulti(10, 20)
print(c, d) 

# 두개의 값이 반환되지만 첫번째 값은 받지 않겠다는 뜻
_, d = funcMulti(10, 20)
print(d)
c, _ = funcMulti(10, 20)
print(c)    
