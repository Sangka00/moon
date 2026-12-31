import os
from gtts import gTTS
from playsound3 import playsound

os.chdir(os.path.dirname(os.path.abspath(__file__)))

file_path = "나의텍스트.txt"
with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

tts = gTTS(text=text, lang='ko')
tts.save("hello.mp3")
playsound("hello.mp3")

"""
    dirname은 directory name(폴더 이름), chdir은 change directory(폴더 변경)의 줄임말입니다. 터미널에서 cd로 폴더를 옮기는 것과 같습니다.
    import os

full_path = os.path.abspath(__file__)   # 코드 파일의 전체 경로
folder = os.path.dirname(full_path)     # 폴더 부분만
os.chdir(folder)                        # 그 폴더로 이동

import os

print("이동 전:", os.getcwd())
os.chdir(os.path.dirname(os.path.abspath(__file__)))
print("이동 후:", os.getcwd())
"""