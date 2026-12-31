import uuid

# 같은 "보고서.pdf"를 세 번 올려도 저장 이름은 매번 달라진다
for number in range(1, 4):
    stored_name = f"{uuid.uuid4().hex}.pdf"
    print(f"{number}번째 보고서.pdf → {stored_name}")