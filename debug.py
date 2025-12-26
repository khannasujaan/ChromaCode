from main import chromaCodeGenerator
import random
from PIL import Image
from pyzbar.pyzbar import decode

def process_qr(image_path, scale_factor):
    try:
        img = Image.open(image_path)
        width, height = img.size
        new_width = width * scale_factor
        new_height = height * scale_factor
        
        final_img = img.resize((new_width, new_height), resample=Image.Resampling.NEAREST)
        final_img.save(image_path)
        # final_img.show()


    except Exception as e:
        print("error:", e)


def scan_qr(image_path):
    data = decode(Image.open(image_path))
    if data:
        return data[0].data.decode('utf-8')
    else: 
        return None


f = open("debugScript.txt", 'w')
f.write("real : scan\n")
f.close()
f = open("debugScript.txt", 'a')
n = 400
for k in range(26):
    for i in range(n):
        if (i >= 26**(k+1)):
            continue
        b = ""
        for j in range(k+1):
            b += chr(random.randint(1, 26)+96)
        f.write(b)
        f.write(" : ")
        chromaCodeGenerator(b*3).save(f"media/qr/qr_final_{j+1}:{i+1}.png")
        process_qr(f"media/qr/qr_final_{j+1}:{i+1}.png", 3)
        if b == scan_qr(f"media/qr/qr_final_{j+1}:{i+1}.png"):
            f.write(f"Test {j+1}:{i+1} passed : {b}\n")
        else:
            f.write(f"\nTest {j+1}:{i+1} failed : {b} : {scan_qr(f"media/qr/qr_final_{j+1}:{i+1}.png")}\n")
f.close()

