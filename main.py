from PIL import ImageDraw, Image
file_qr_base = open("media/helper/baseframe.txt", "r")
base_frame_text = file_qr_base.readlines()


def drawBaseFrame(base_frame_text, qr):
    for i in range(33):
        for j in range(0, 65, 2):
            if (base_frame_text[i][j] == '0'):
                qr.putpixel((int(j/2), i),(255, 255, 255))
            elif (base_frame_text[i][j] == '1'):
                qr.putpixel((int(j/2), i),(0, 0, 0))


def intToBytes(n, k=8):
    int_in_bytes = ""
    for i in range(k-1, -1, -1):
        if (n//(2**i) == 1):
            int_in_bytes += "1"
            n -= (2**i)
        else:
            int_in_bytes += "0"
    return int_in_bytes


def stringToBytes(data):
    data_bytes = ""
    data_bytes += "0100"                                #instruction that the data is binary (ASCII)
    data_bytes += (intToBytes(len(data)))               #the number of charecters in the data
    for i in data:
        data_bytes += (intToBytes(ord(i)))
    data_bytes += "0000"                                #padding to make it 8 bits
    return data_bytes                                   #data in bytes from the start
    


encode_text = "www.github.com/khannasujaan"

qr = Image.new("RGB", (33, 33), "cyan")
draw = ImageDraw.Draw(qr)
drawBaseFrame(base_frame_text, qr)
qr.show()