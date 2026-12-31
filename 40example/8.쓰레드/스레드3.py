import threading   # 쓰레드를 쓰기 위한 모듈
import time        # 잠깐 멈추기(sleep) 기능을 쓰기 위한 모듈


# 쓰레드가 실행할 작업: 파일 다운로드를 흉내 낸 함수
# name: 파일 이름, seconds: 걸리는 시간(초)
def download(name, seconds):
    print(f"{name} 다운로드 시작")
    time.sleep(seconds)          # 다운로드에 걸리는 시간이라고 가정
    print(f"{name} 다운로드 완료")


start = time.time()              # 시작 시각 기록

# 쓰레드 2개 생성: args는 함수에 넘겨줄 값
t1 = threading.Thread(target=download, args=("파일A", 2))
t2 = threading.Thread(target=download, args=("파일B", 3))

# 두 쓰레드 시작: 동시에 다운로드가 진행됨
t1.start()
t2.start()

print("메인: 다운로드가 끝나기를 기다리는 중...")

# join(): 해당 쓰레드가 끝날 때까지 메인이 여기서 기다림
t1.join()                        # 파일A가 끝날 때까지 대기
t2.join()                        # 파일B가 끝날 때까지 대기

# 두 쓰레드가 모두 끝난 뒤에야 아래 코드가 실행됨
print("메인: 모든 다운로드 완료! 파일을 합칩니다")
print(f"걸린 시간: {time.time() - start:.1f}초")