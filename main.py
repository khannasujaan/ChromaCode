from PIL import ImageDraw, Image
file_qr_base = open("media/helper/baseframe.txt", "r")
#variable "base_frame_text" stores the text file "baseframe.txt"
base_frame_text = file_qr_base.readlines()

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
    return data_bytes                                   #data in bytes from the start
    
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
    #print("called next square for", initial_square, ":- ", final_square, base_frame_text[x_final][y_final*2])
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
        #print(squareToBeColoured)



def makeQR(encode_text, base_frame_text, color_of_qr="CMY"):
    qr = Image.new("RGB", (33, 33), "white")
    draw = ImageDraw.Draw(qr)
    drawBaseFrame(base_frame_text, qr, color_of_qr)
    start = (28, 28)
    dataFeedToQr(stringToBytes(encode_text), qr, start, color_of_qr)
    return qr




encode_text = "www.github.com/khannasujaan"
qr_cya = makeQR(encode_text[0:9], base_frame_text, "C")
qr_mag = makeQR(encode_text[9:18], base_frame_text, "M")
qr_yel = makeQR(encode_text[18:27], base_frame_text, "Y")
#qr_cya.save("qr_cya.png")
#qr_mag.save("qr_mag.png")
#qr_yel.save("qr_yel.png")
qr_cya.show()
qr_mag.show()
qr_yel.show()