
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
def nextSquare(initial_square, base_frame_text):
    x, y = initial_square

    if ((x==11) and (y==13)):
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
        return nextSquare(final_square, base_frame_text)
    else: 
        return final_square
        

#paint the colours based on the idea 
def dataFeedToQr(data, qr, bottomright, color, base_frame_text):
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

        squareToBeColoured = nextSquare(squareToBeColoured, base_frame_text)
        # print(squareToBeColoured)
