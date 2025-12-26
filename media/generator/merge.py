from PIL import Image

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




# ------------------------COLOR SECTION--------------------------------

# merges three colour subtractively
def subtractiveMix(c1, c2=(0,0,0), c3=(0,0,0)):
    c1_x, c1_y, c1_z = c1
    c2_x, c2_y, c2_z = c2
    c3_x, c3_y, c3_z = c3
    return (255*(int(c1_x/128)^int(c2_x/128)^int(c3_x/128)), 255*(int(c1_y/128)^int(c2_y/128)^int(c3_y/128)), 255*(int(c1_z/128)^int(c2_z/128)^int(c3_z/128)))


#-----------------------MERGING SECTION---------------------------------


def mergerOfThreeQR(qr_c, qr_m, qr_y, base_frame_text, qr):
    for i in range(33):
        for j in range(0, 65, 2):
            if ((base_frame_text[i][j] == '-') or (base_frame_text[i][j] == '$')):
                c = qr_c.getpixel((int(j/2), i))
                m = qr_m.getpixel((int(j/2), i))
                y = qr_y.getpixel((int(j/2), i))
                result = subtractiveMix(c, m, y)
                qr.putpixel((int(j/2), i), result)
                # print((int(j/2), i), c, m, y, result)   


def makeMergedQR(qr_c, qr_m, qr_y, base_frame_text):
    qr = Image.new("RGB", (33, 33), "white")
    drawBaseFrame(base_frame_text, qr, "CMY")
    mergerOfThreeQR(qr_c, qr_m, qr_y, base_frame_text, qr)
    return qr
