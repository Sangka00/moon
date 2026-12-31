import threading   # 쓰레드를 쓰기 위한 모듈
import time        # 잠깐 멈추기(sleep) 기능을 쓰기 위한 모듈


# 쓰레드가 실행할 작업을 함수로 정의
def thread_1():
    while True:                  # 무한 반복
        print("쓰레드1 동작")     # 화면에 출력
        time.sleep(1.0)          # 1초 쉬고 다시 반복


# 쓰레드 생성: 아직 실행은 안 되고 준비만 된 상태
t1 = threading.Thread(target=thread_1)

# 데몬 쓰레드로 설정: 메인이 끝나면 이 쓰레드도 함께 종료됨
# 주의: 반드시 start() 보다 먼저 써야 함! (나중에 쓰면 RuntimeError 발생)
t1.daemon = True

# 쓰레드 시작: 이때부터 thread_1 함수가 메인과 별도로 실행됨
t1.start()


# 메인 코드: 쓰레드1과 동시에 실행됨
# Ctrl + C 로 메인을 멈추면 데몬인 쓰레드1도 같이 종료됨
while True:                      # 무한 반복
    print("메인동작")             # 화면에 출력
    time.sleep(2.0)              # 2초 쉬고 다시 반복