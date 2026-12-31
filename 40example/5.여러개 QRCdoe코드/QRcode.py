# 설치: python -m pip install "qrcode[pil]"
# 텍스트 파일을 한 줄씩 읽어, 줄마다 QR코드 이미지를 만드는 프로그램

import os       # 폴더 이동 등 운영체제 기능
import qrcode   # QR코드를 만드는 라이브러리

# 현재 폴더를 이 코드 파일이 있는 폴더로 변경
# (텍스트 파일을 여기서 찾고, 이미지도 여기에 저장함)
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# 읽을 파일 이름 (한 줄에 주소 하나씩 적어 둠)
file_path = 'QRCODE_File.txt'

# 파일 열기: 'rt' = 텍스트 읽기 모드, utf-8 = 한글이 깨지지 않게 하는 인코딩
# with를 쓰면 작업이 끝난 뒤 파일이 자동으로 닫힘
with open(file_path, 'rt', encoding='utf-8') as f:
    lines = []                    # 읽은 내용을 담을 빈 리스트
    for line in f:                # 파일에서 한 줄씩 꺼냄
        line = line.strip()       # 앞뒤 공백과 줄바꿈(\n) 제거
        if line:                  # 빈 줄이 아니면
            lines.append(line)    # 리스트에 추가

# 리스트에서 번호(i)와 내용(qr_data)을 함께 꺼내며 반복
# start=1 : 번호를 0이 아닌 1부터 시작
for i, qr_data in enumerate(lines, start=1):
    # 저장할 파일 이름: QRcode_1.png, QRcode_2.png ...
    # 주소에 있는 / 와 : 는 파일 이름에 쓸 수 없어서 번호를 사용
    save_path = f"QRcode_{i}.png"

    qr_img = qrcode.make(qr_data)     # 내용을 QR코드 이미지로 만듦
    qr_img.save(save_path)            # 이미지를 파일로 저장
    print(save_path, "<-", qr_data)   # 저장한 파일과 내용을 화면에 출력