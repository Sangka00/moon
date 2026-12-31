# 파일 하나를 원하는 폴더에 원하는 이름으로 복사하는 프로그램
#
# 사용 방법
#   1) 맨 아래 "여기만 고치세요" 부분의 값 네 개를 바꾼다.
#   2) 윈도우 명령창(PowerShell)에서 실행한다:  python D:\Project\Sample_Code\copy_file.py

import shutil              # 파일을 복사하는 도구
from pathlib import Path   # 파일과 폴더의 위치를 다루는 도구


def copy_file(source_folder, source_name, target_folder, target_name):
    """원본 폴더의 파일을 복사할 폴더에 새 이름으로 복사한다."""

    # 폴더와 파일 이름을 이어 붙여 전체 위치를 만든다
    original = Path(source_folder) / source_name
    copied = Path(target_folder) / target_name

    # 원본 파일이 없으면 안내하고 멈춘다
    if not original.is_file():
        print("원본 파일이 없습니다:", original)
        return

    # 같은 이름의 파일이 이미 있으면, 덮어써서 내용이 사라지지 않도록 멈춘다
    if copied.exists():
        print("같은 이름의 파일이 이미 있습니다:", copied)
        return

    # 복사할 폴더가 없으면 새로 만든다
    copied.parent.mkdir(parents=True, exist_ok=True)

    # 원본을 읽기용(rb)으로, 복사본을 쓰기용(wb)으로 열고 내용을 옮겨 담는다
    with original.open("rb") as source, copied.open("wb") as target:
        shutil.copyfileobj(source, target)

    print("복사했습니다:", original, "→", copied)


# 이 파일을 직접 실행했을 때만 아래 내용이 실행된다
if __name__ == "__main__":
    # ----- 여기만 고치세요 -----
    # 폴더 앞의 r은 \ 표시를 글자 그대로 읽으라는 뜻이니 지우지 않는다
    # 폴더 끝에는 \ 를 붙이지 않는다 (붙이면 오류가 난다)
    source_folder = r"D:\Project\Sample_Code\원본폴더"    # 원본 파일이 있는 폴더
    source_name = "원본.txt"                               # 원본 파일 이름
    target_folder = r"D:\Project\Sample_Code\Taget"    # 복사할 폴더
    target_name = "aaa.txt"                             # 복사한 뒤의 파일 이름
    # ---------------------------

    copy_file(source_folder, source_name, target_folder, target_name)
