# gtts 문자를 음성으로 변환하는 라이브러리
# python -m pip install gtts
# python.exe -m pip install --upgrade pip
# python -m pip install playsound3
from  gtts import gTTS
from playsound3 import playsound

text = "안녕하세요. 반갑습니다."
tts = gTTS(text=text, lang='ko')
tts.save("hello.mp3")   
playsound("hello.mp3")
