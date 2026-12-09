import qrcode 
data = " https://instagram.com"


qr = qrcode.QRCode(version=1, box_size=10, border=4)
qr.add_data(data)
qr.make(fit=True)



img = qr.make_image(fill_color="brown", back_color="white")
img.save("insta_qr.png")


print("Qr Code dyal Insta wajed! Smeyto insta_qr.png")
