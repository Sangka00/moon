from pathlib import Path

INDEX_PAGE = Path(__file__).parent / "index.html"

print("이 파일의 위치:", Path(__file__))
print("들어 있는 폴더:", Path(__file__).parent)
print("화면 파일 위치:", INDEX_PAGE)
print("실제로 있는가?", INDEX_PAGE.exists())   # 위치만 만든 것이라 파일이 없으면 False