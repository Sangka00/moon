# python -m pip install "qrcode[pil]"
import qrcode

qr_data = "https://www.naver.com"
qr_img = qrcode.make(qr_data)

save_path = "QRcode_naver.png"
qr_img.save(save_path)
print("저장 완료:", save_path)
