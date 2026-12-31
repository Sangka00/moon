# 설치: python -m pip install currencyconverter requests
# 유럽중앙은행(ECB)의 환율로 돈을 환산하는 프로그램 (인터넷 연결 필요)

import requests                                    # 인터넷에서 파일을 내려받는 라이브러리
from currency_converter import CurrencyConverter   # 환율 계산 라이브러리

# 최신 환율 파일의 주소와, 내 PC에 저장할 파일 이름
url = 'https://www.ecb.europa.eu/stats/eurofxref/eurofxref.zip'
file_name = 'eurofxref.zip'

# 환율 파일 내려받기 (10초 동안 응답이 없으면 중단)
res = requests.get(url, timeout=10)
res.raise_for_status()   # 내려받기에 실패했으면 여기서 오류를 알려 줌

# 내려받은 내용을 파일로 저장
# 'wb' = 글자가 아닌 데이터(zip, 이미지 등)를 쓰는 모드
with open(file_name, 'wb') as f:
    f.write(res.content)

# 저장한 파일로 환율 계산기(cc)를 만듦
cc = CurrencyConverter(file_name)

# 사용할 수 있는 통화 코드 출력 (USD=달러, KRW=원, JPY=엔)
print(cc.currencies)

# convert(금액, 바꾸기 전 통화, 바꾼 후 통화)
won = cc.convert(100, 'USD', 'KRW')

# :,.0f = 천 단위마다 쉼표를 찍고 소수점 없이 출력
print(f"100달러 = {won:,.0f}원")