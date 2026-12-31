# Path 연습: 파일과 폴더의 위치를 다루는 도구
# 등재 모듈에서는 확장자를 확인하고 저장할 위치를 만들 때 쓴다.

from pathlib import Path

file = Path("Taget") / "aaa.txt"   # / 로 폴더와 파일 이름을 이어 붙인다

print("전체 위치:", file)
print("파일 이름:", file.name)
print("확장자:", file.suffix)
print("소문자로 바꾼 확장자:", file.suffix.lower())   # .PDF와 .pdf를 똑같이 다루기 위해
print("실제로 있는 파일인가?", file.exists())          # 위치만 적었을 뿐 파일을 만들지는 않았다
