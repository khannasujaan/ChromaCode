from PIL import Image
from .merge import drawBaseFrame
from .zigzag import dataFeedToQr


#-------------------------DATA HANDLING----------------------------

#coverts an int to (usually) 8 bits
def intToBytes(n, k=8):
    int_in_bytes = ""
    for i in range(k-1, -1, -1):
        if (n//(2**i) == 1):
            int_in_bytes += "1"
            n -= (2**i)
        else:
            int_in_bytes += "0"
    return int_in_bytes

#converts a given string to the binary data
#returns-> mode indicator (0100) + length of data bytes + individual ascii code for charecters + terminator (0000) 
def stringToBytes(data):
    data_bytes = ""
    data_bytes += "0100"                                #instruction that the data is binary (ASCII)
    data_bytes += (intToBytes(len(data)))               #the number of charecters in the data
    for i in data:
        data_bytes += (intToBytes(ord(i)))
    data_bytes += "0000"                                #padding to make it 8 bits
    # byte_padding_codewords = 28 - (len(data)+2)                      <------------------------------------------------ in final cut to be used
    byte_padding_codewords = 44 - (len(data)+2)
    if byte_padding_codewords < 0:
        raise ValueError("2-M QR can't store this much information")
    for i in range(byte_padding_codewords):
        if (i%2==0):
            data_bytes += "11101100"
        else:
            data_bytes += "00010001"
    return data_bytes                                   #data in bytes from the start



#---------------------------CREATE A QR FROM SCRATCH---------------------------------


def makeQR(encode_text, base_frame_text, color_of_qr="CMY"):
    qr = Image.new("RGB", (33, 33), "white")
    drawBaseFrame(base_frame_text, qr, color_of_qr)
    start = (28, 28)
    dataFeedToQr(stringToBytes(encode_text), qr, start, color_of_qr, base_frame_text)
    return qr

