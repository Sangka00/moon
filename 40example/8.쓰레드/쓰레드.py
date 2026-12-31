import threading   # 쓰레드(동시에 여러 작업 실행)를 쓰기 위한 모듈
import time        # 잠깐 멈추기(sleep) 기능을 쓰기 위한 모듈


# 쓰레드가 실행할 작업을 함수로 정의
def thread_1():
    while True:                  # 무한 반복
        print("쓰레드1 동작")     # 화면에 출력
        time.sleep(1.0)          # 1초 쉬고 다시 반복


# 쓰레드 생성: target에 실행할 함수를 지정
# 주의: thread_1() 처럼 괄호를 붙이면 안 됨! (괄호를 붙이면 그 자리에서 바로 실행됨)
t1 = threading.Thread(target=thread_1)

# 쓰레드 시작: 이때부터 thread_1 함수가 메인 코드와 별도로 실행됨
t1.start()


# 메인 코드: 쓰레드1이 끝나기를 기다리지 않고 바로 실행됨
while True:                      # 무한 반복
    print("메인동작")             # 화면에 출력
    time.sleep(2.0)              # 2초 쉬고 다시 반복