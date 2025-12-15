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
def drawBaseFrame(base_frame_text, qr):
    for i in range(33):
        for j in range(0, 65, 2):
            if (base_frame_text[i][j] == '0'):
                qr.putpixel((int(j/2), i),(255, 255, 255))
            elif (base_frame_text[i][j] == '1'):
                qr.putpixel((int(j/2), i),(0, 0, 0))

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
def dataFeedToQr(data, qr, bottomright):
    squareToBeColoured = bottomright
    for i in data:
        i = int(i)
        qr.putpixel(squareToBeColoured,(255*(1-i), 255*(1-i), 255*(1-i)))
        squareToBeColoured = nextSquare(squareToBeColoured)
        #print(squareToBeColoured)

encode_text = "www.github.com/khannasujaan"

qr = Image.new("RGB", (33, 33), "cyan")
draw = ImageDraw.Draw(qr)

drawBaseFrame(base_frame_text, qr)
start = (28, 28)
dataFeedToQr(stringToBytes(encode_text), qr, start)
qr.show()