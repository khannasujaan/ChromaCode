from PIL import ImageDraw, Image
import rating
file_qr_base = open("media/helper/baseframe.txt", "r")
#variable "base_frame_text" stores the text file "baseframe.txt"
base_frame_text = file_qr_base.readlines()


# ------------------------COLOR SECTION--------------------------------

# merges three colour subtractively
def subtractiveMix(c1, c2=(0,0,0), c3=(0,0,0)):
    c1_x, c1_y, c1_z = c1
    c2_x, c2_y, c2_z = c2
    c3_x, c3_y, c3_z = c3
    return (255*(int(c1_x/128)^int(c2_x/128)^int(c3_x/128)), 255*(int(c1_y/128)^int(c2_y/128)^int(c3_y/128)), 255*(int(c1_z/128)^int(c2_z/128)^int(c3_z/128)))

def invertColorForMasking(data, c, m, y):
    r, g, b = data
    if ((int(r/128)==1)&(int(g/128)==1)&(int(b/128)==1)):
        return (255*(m^y), 255*(c^y), 255*(c^m))
    return (255, 255, 255)


#-------------------------MASKING SECTION----------------------------------

# Masking patterns
# 0	    (row + column) mod 2 == 0
# 1	    (row) mod 2 == 0
# 2	    (column) mod 3 == 0
# 3	    (row + column) mod 3 == 0
# 4	    ( floor(row / 2) + floor(column / 3) ) mod 2 == 0
# 5	    ((row * column) mod 2) + ((row * column) mod 3) == 0
# 6	    ( ((row * column) mod 2) + ((row * column) mod 3) ) mod 2 == 0
# 7	    ( ((row + column) mod 2) + ((row * column) mod 3) ) mod 2 == 0

class Masker:
    def __init__(self, qr, base_frame_text):
        self.qr = qr
        self.base_frame_text = base_frame_text

    def mask0(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if (((i - 4) + (j - 4)) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask1(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if ((i - 4) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask2(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if ((j - 4) % 3 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask3(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if (((i - 4) + (j - 4)) % 3 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask4(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if (((int((i-4)/2))+(int((j-4)/3))) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask5(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if ((((i-4)*(j-4))%2+(((i-4)*(j-4))%3)) == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask6(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if ((((i-4)*(j-4))%2+(((i-4)*(j-4))%3)) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask7(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (base_frame_text[j][2*i] == '-'):
                    if ((((i-4)+(j-4))%2+(((i-4)*(j-4))%3)) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)
    

def mask(qr, color):
    # masks = {}
    qrPenaltyCalculator = rating.PenaltyCalculator(color)
    masks = []
    penaltys = []
    # qr.show()
    masker1 = Masker(qr, base_frame_text)
    masks.append(masker1.mask0(color))
    masks.append(masker1.mask1(color))
    masks.append(masker1.mask2(color))
    masks.append(masker1.mask3(color))
    masks.append(masker1.mask4(color))
    masks.append(masker1.mask5(color))
    masks.append(masker1.mask6(color))
    masks.append(masker1.mask7(color))
    for i in masks:
        # i.show()
        penaltys.append(qrPenaltyCalculator.penalty(i[0]))
    best_mask = masks[penaltys.index(min(penaltys))]
    print(color, penaltys, penaltys.index(min(penaltys)))
    # best_mask[1].show()
    return best_mask[0]

        

#------------------------BASE FRAME----------------------------

#draws the basic layout which is common to every qr code
def drawBaseFrame(base_frame_text, qr, color):
    c = "C" in color.upper()
    m = "M" in color.upper()    
    y = "Y" in color.upper()
    for i in range(33):
        for j in range(0, 65, 2):
            if (base_frame_text[i][j] == '0'):
                qr.putpixel((int(j/2), i),(255, 255, 255))
            elif (base_frame_text[i][j] == '1'):
                if (color.upper() == "CMY"):
                    qr.putpixel((int(j/2), i), (0, 0, 0))
                else:
                    qr.putpixel((int(j/2), i),(255*(m^y), 255*(c^y), 255*(c^m)))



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



#---------------------------ZIGZAG PATTERN------------------------------   


#takes a pixel and returns a pixel left to it
def goLeft(square):
    x, y = square
    return ((x-1, y))

#takes a pixel and returns a pixel diagnolly up and right to it
def goUpRight(square):
    x, y = square
    return (x+1, y-1)

#takes a pixel and returns a pixel diagnolly bottom and right to it
def goBottomRight(square):
    x, y = square
    return (x+1, y+1)


#feeding in data in the qr code in zigzag manner
def nextSquare(initial_square):
    x, y = initial_square

    if ((x==11)&(y==13)):
        final_square = (9, 13)
    # Right side of the vertical timing pattern
    elif (x > 10):
        if (x % 2 == 0):
            final_square = goLeft(initial_square)
        elif ((x-3) % 4 == 0):
            if (y == 4):
                final_square = goLeft(initial_square)
            else:
                final_square = goUpRight(initial_square)
        else:
            if (y == 28):
                final_square = goLeft(initial_square)
            else:
                final_square = goBottomRight(initial_square)
    # Left siide of the vertical timing pattern
    else:
        if (x % 2 == 1):
            final_square = goLeft(initial_square)
        elif (x % 4 == 0):
            if (y == 20):
                final_square = goLeft(initial_square)
            else:
                final_square = goBottomRight(initial_square)
        else:
            if (y == 13):
                final_square = goLeft(initial_square)
            else:
                final_square = goUpRight(initial_square)
    x_final, y_final = final_square
    # print("called next square for", initial_square, ":- ", final_square, base_frame_text[x_final][y_final*2])
    if (base_frame_text[x_final][2*y_final]!='-'):
        return nextSquare(final_square)
    else: 
        return final_square
        

#paint the colours based on the idea 
def dataFeedToQr(data, qr, bottomright, color):
    squareToBeColoured = bottomright
    c = "C" in color.upper()
    m = "M" in color.upper()    
    y = "Y" in color.upper()
    
    for i in data:
        i = int(i)
        #(white, red), (white, blue), (white, green) qrs
        if (color.upper()=="CMY"):
            qr.putpixel(squareToBeColoured,(255*(1-i), 255*(1-i), 255*(1-i)))
        else:
            if i==0:
                qr.putpixel(squareToBeColoured, (255, 255, 255))
            else:
                qr.putpixel(squareToBeColoured,(255*(m^y), 255*(c^y), 255*(c^m)))

        squareToBeColoured = nextSquare(squareToBeColoured)
        # print(squareToBeColoured)

#---------------------------CREATE A QR FROM SCRATCH---------------------------------


def makeQR(encode_text, base_frame_text, color_of_qr="CMY"):
    qr = Image.new("RGB", (33, 33), "white")
    draw = ImageDraw.Draw(qr)
    drawBaseFrame(base_frame_text, qr, color_of_qr)
    start = (28, 28)
    dataFeedToQr(stringToBytes(encode_text), qr, start, color_of_qr)
    return qr


#-----------------------MERGING SECTION---------------------------------


def mergerOfThreeQR(qr_c, qr_m, qr_y, base_frame_text, qr):
    for i in range(33):
        for j in range(0, 65, 2):
            if ((base_frame_text[i][j] == '-')|(base_frame_text[i][j] == '$')):
                c = qr_c.getpixel((int(j/2), i))
                m = qr_m.getpixel((int(j/2), i))
                y = qr_y.getpixel((int(j/2), i))
                result = subtractiveMix(c, m, y)
                qr.putpixel((int(j/2), i), result)
                # print((int(j/2), i), c, m, y, result)   


def makeMergedQR(qr_c, qr_m, qr_y, base_frame_text):
    qr = Image.new("RGB", (33, 33), "white")
    draw = ImageDraw.Draw(qr)
    drawBaseFrame(base_frame_text, qr, "CMY")
    mergerOfThreeQR(qr_c, qr_m, qr_y, base_frame_text, qr)
    return qr



encode_text = "https://chatgpt.com/c/69411fcf-effc-8323-9c93-396f8c4c7314"
qr_cya = makeQR(encode_text[0:int(len(encode_text)/3)], base_frame_text, "C")
qr_mag = makeQR(encode_text[int(len(encode_text)/3):int(len(encode_text)/3*2)], base_frame_text, "M")
qr_yel = makeQR(encode_text[int(len(encode_text)/3*2):], base_frame_text, "Y")
# qr_cya.save("qr_cya.png")
# qr_mag.save("qr_mag.png")
# qr_yel.save("qr_yel.png")
qr_cya = mask(qr_cya, "C")
qr_mag = mask(qr_mag, "M")
qr_yel = mask(qr_yel, "Y")
# qr_cya.show()
# qr_mag.show()
# qr_yel.show()
qr_mixed = makeMergedQR(qr_cya, qr_mag, qr_yel, base_frame_text)
qr_mixed.show()
# qr_mixed.save("qr_final.png")
