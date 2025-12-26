from media.generator.mask import mask
from media.generator.merge import makeMergedQR
from media.generator.qrgen import makeQR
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
    # qr_mixed.save("qr_final.png")
    return qr_mixed

if __name__ == "__main__":
    chromaCodeGenerator("fqfqfq").show()
