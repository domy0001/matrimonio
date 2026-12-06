import qrcode

url = "https://github.com/domy0001/matrimonio/iban/index.html"
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
qr.add_data(url)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save("pagamento_qr.png")