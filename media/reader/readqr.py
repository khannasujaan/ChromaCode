from PIL import Image
from ..generator.zigzag import nextSquare
from ..generator.mask import Masker
from ..generator.errorcorrection import bytesToInt
from ..reader.BCH import BCH
from ..reader.RS import RSErrorCorrection


def getQrs(qr_mixed):
    try:
        c, m, y = qr_mixed.split()
    except:
        c, m, y, a = qr_mixed.split()
    c = Image.merge("RGB", (c, c, c))
    m = Image.merge("RGB", (m, m, m))
    y = Image.merge("RGB", (y, y, y))
    return c, m, y


def getFormatVersion(qr):
    strip1 = (4, 12)
    strip2 = (12, 28)
    format1 = ""
    format2 = ""
    for i in range(15):

        format1 += str(1-int(qr.getpixel(strip1)[0]/128))
        format2 += str(1-int(qr.getpixel(strip2)[0]/128))
        
        if (strip1 == (12, 11)):
            strip1 = (12, 9)
        elif (strip1[0] == 12):
            strip1 = (strip1[0], strip1[1]-1)
        elif (strip1 == (9, 12)):
            strip1 = (11, 12)
        else:
            strip1 = (strip1[0]+1, strip1[1])

        if (strip2 == (12, 22)):
            strip2 = (21, 12)
        elif (strip2[1] == 12):
            strip2 = (strip2[0]+1, strip2[1])
        else:
            strip2 = (strip2[0], strip2[1]-1)
    
    final_format = BCH(format1, format2)
    if (final_format is None):
        print("Couldn't Scan")
        quit()
    return final_format



def getData(qr, base_frame_text):
    start = (28, 28)
    square_to_read_from = start
    data = ""
    while (square_to_read_from != (-5, 20)):
        r, g, b = qr.getpixel(square_to_read_from)
        r = int(r/128)
        g = int(g/128)
        b = int(b/128)
        data += str((1-r) | (1-g)| (1-b))
        square_to_read_from = nextSquare(square_to_read_from, base_frame_text)
    data = data[:352]
    return data



def unmaskQr(qr, format, base_frame_text):
    mask_number = format[2:5]
    unmasker = Masker(qr, base_frame_text)
    match mask_number:
        case "000":
            qr = unmasker.mask0("CMY")
        case "001":
            qr = unmasker.mask1("CMY")
        case "010":
            qr = unmasker.mask2("CMY")
        case "011":
            qr = unmasker.mask3("CMY")
        case "100":
            qr = unmasker.mask4("CMY")
        case "101":
            qr = unmasker.mask5("CMY")
        case "110":
            qr = unmasker.mask6("CMY")
        case "111":
            qr = unmasker.mask7("CMY")
    qr = qr[0]
    return qr



def displayData(data):
    data_list = []
    for i in range(int(len(data)/8)):
        data_list.append(int(data[8*i])*128 + int(data[8*i+1])*64 
                          + int(data[8*i+2])*32 + int(data[8*i+3])*16 
                          + int(data[8*i+4])*8 + int(data[8*i+5])*4 
                          + int(data[8*i+6])*2 + int(data[8*i+7])*1)
    
    print("Read   Polynomial : ", end = "")
    for i in data_list:
        print(i, end= " ")
    print()


def getInfo(qr, base_frame_text):
    raw_format = getFormatVersion(qr)
    qr = unmaskQr(qr, raw_format, base_frame_text)
    # qr.show()
    data = getData(qr, base_frame_text)
    decoded_text = ""

    # Error correction
    # print(data)
    data = RSErrorCorrection(data)

    # print(data)
    if (data[:4] == "0100"):
        n = bytesToInt(data[4:12])
        for i in range(n):
            decoded_text += chr(bytesToInt(data[12+8*i:20+8*i]))
    
    
    return decoded_text

    

