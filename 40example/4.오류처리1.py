# try문에 에러가 발생하면 except문으로 넘어가서 에러를 처리한다.
try:
    abcd
except Exception as e:
    print("에러발생", e)    