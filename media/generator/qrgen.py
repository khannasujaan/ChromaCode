from PIL import Image
from .merge import drawBaseFrame
from .zigzag import dataFeedToQr
from .errorcorrection import intToBytes, errorCorrectionBits


#-------------------------DATA HANDLING----------------------------


#converts a given string to the binary data
#returns-> mode indicator (0100) + length of data bytes + individual ascii code for charecters + terminator (0000) 
def stringToBytes(data):
    data_bytes = ""
    data_bytes += "0100"                                #instruction that the data is binary (ASCII)
    data_bytes += (intToBytes(len(data)))               #the number of charecters in the data
    for i in data:
        data_bytes += (intToBytes(ord(i)))
    data_bytes += "0000"                                #padding to make it 8 bits
    byte_padding_codewords = 28 - (len(data)+2)
    if byte_padding_codewords < 0:
        raise ValueError("2-M QR can't store this much information")
    for i in range(byte_padding_codewords):
        if (i%2==0):
            data_bytes += "11101100"
        else:
            data_bytes += "00010001"
    # print("Data without EC :", data_bytes)
    data_bytes += errorCorrectionBits(data_bytes)
    # print("Data :", data_bytes)
    return data_bytes                                   #data in bytes from the start



#---------------------------CREATE A QR FROM SCRATCH---------------------------------


def makeQR(encode_text, base_frame_text, color_of_qr="CMY"):
    qr = Image.new("RGB", (33, 33), "white")
    drawBaseFrame(base_frame_text, qr, color_of_qr)
    start = (28, 28)
    # print(color_of_qr, stringToBytes(encode_text))
    dataFeedToQr(stringToBytes(encode_text), qr, start, color_of_qr, base_frame_text)
    return qr

