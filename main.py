from PIL import Image
from media.generator.mask import mask
from media.generator.merge import makeMergedQR
from media.generator.qrgen import makeQR
from media.reader.readqr import getInfo, getQrs

file_qr_base = open("media/helper/baseframe.txt", "r")
#variable "base_frame_text" stores the text file "baseframe.txt"
base_frame_text = file_qr_base.readlines()


def chromaCodeGenerator(encode_text):
    
    qr_cya = makeQR(encode_text[0:int(len(encode_text)/3)], base_frame_text, "C")
    qr_mag = makeQR(encode_text[int(len(encode_text)/3):int(len(encode_text)/3*2)], base_frame_text, "M")
    qr_yel = makeQR(encode_text[int(len(encode_text)/3*2):], base_frame_text, "Y")
    # qr_cya.show()
    # qr_mag.show()
    # qr_yel.show()
    qr_cya = mask(qr_cya, "C", base_frame_text)
    qr_mag = mask(qr_mag, "M", base_frame_text)
    qr_yel = mask(qr_yel, "Y", base_frame_text)
    # qr_cya.show()
    # qr_mag.show()
    # qr_yel.show()
    qr_mixed = makeMergedQR(qr_cya, qr_mag, qr_yel, base_frame_text)
    # qr_mixed.show()
    qr_mixed.save("media/qr/qr_final.png")
    return qr_mixed



def chromaCodeReader(qr_mixed):
    qr_cya, qr_mag, qr_yel = getQrs(qr_mixed)
    data_cya = getInfo(qr_cya, base_frame_text)
    data_mag = getInfo(qr_mag, base_frame_text)
    data_yel = getInfo(qr_yel, base_frame_text)
    data = data_cya + data_mag + data_yel
    return data



if __name__ == "__main__":
    qr = chromaCodeGenerator("https://github.com/khannasujaan")
    print(chromaCodeReader(Image.open("media/qr/qr_final.png")))
