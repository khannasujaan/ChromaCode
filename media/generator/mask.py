from .errorcorrection import formatVersion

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



def invertColorForMasking(data, c, m, y):
    r, g, b = data
    if ((int(r/128)==1) and (int(g/128)==1) and (int(b/128)==1)):
        return (255*(m^y), 255*(c^y), 255*(c^m))
    return (255, 255, 255)



def drawFormatStrip(data, qr, c, m, y):
    start1 = (4, 12)
    start2 = (12, 28)
    for i in data:
        if i == "1":
            qr.putpixel(start1,(255*(m^y), 255*(c^y), 255*(c^m)))
            qr.putpixel(start2,(255*(m^y), 255*(c^y), 255*(c^m)))
        
        if (start1 == (12, 11)):
            start1 = (12, 9)
        elif (start1[0] == 12):
            start1 = (start1[0], start1[1]-1)
        elif (start1 == (9, 12)):
            start1 = (11, 12)
        else:
            start1 = (start1[0]+1, start1[1])

        if (start2 == (12, 22)):
            start2 = (21, 12)
        elif (start2[1] == 12):
            start2 = (start2[0]+1, start2[1])
        else:
            start2 = (start2[0], start2[1]-1)



class Masker:
    def __init__(self, qr, base_frame_text):
        self.qr = qr
        self.base_frame_text = base_frame_text

    def mask0(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        format = formatVersion("000")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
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
        format = formatVersion("001")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
                    if ((j - 4) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask2(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        format = formatVersion("010")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
                    if ((i - 4) % 3 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask3(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        format = formatVersion("011")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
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
        format = formatVersion("100")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
                    if (((int((j-4)/2))+(int((i-4)/3))) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)

    def mask5(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper()    
        self.y = "Y" in color.upper()
        self.qrmasked = self.qr.copy()
        format = formatVersion("101")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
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
        format = formatVersion("110")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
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
        format = formatVersion("111")
        drawFormatStrip(format, self.qrmasked, self.c, self.m, self.y)
        self.qr_mask = self.qrmasked.copy()
        for i in range(33):
            for j in range(33):
                if (self.base_frame_text[j][2*i] == '-'):
                    if ((((i-4)+(j-4))%2+(((i-4)*(j-4))%3)) % 2 == 0):
                        self.qr_mask.putpixel((i,j),(0,0,0))
                        self.qrmasked.putpixel((i,j),invertColorForMasking(self.qr.getpixel((i, j)), self.c, self.m, self.y))

        # self.qr_mask.show()
        return (self.qrmasked, self.qr_mask)
    



#---------------------------RATING MASKINg PATTERNS------------------------------

# The four penalty rules can be summarized as follows:

# The first rule gives the QR code a penalty for each group of five or more same-colored modules in a row (or column).
# The second rule gives the QR code a penalty for each 2x2 area of same-colored modules in the matrix.
# The third rule gives the QR code a large penalty if there are patterns that look similar to the finder patterns.
# The fourth rule gives the QR code a penalty if more than half of the modules are dark or light, with a larger penalty for a larger difference.


def getRowData(i, qr):
    data = ""
    for j in range(25):
        if ((int(qr.getpixel((j, i))[0]/128)==1)
            and (int(qr.getpixel((j, i))[1]/128)==1)
            and (int(qr.getpixel((j, i))[2]/128)==1)):
            data += "0"
        else:
            data += "1"
    return data

def getColumnData(i, qr):
    data = ""
    for j in range(25):
        if ((int(qr.getpixel((i, j))[0]/128)==1)
            and (int(qr.getpixel((i, j))[1]/128)==1)
            and (int(qr.getpixel((i, j))[2]/128)==1)):
            data += "0"
        else:
            data += "1"
    return data


class PenaltyCalculator:
    def __init__(self, color):
        self.c = "C" in color.upper()
        self.m = "M" in color.upper() 
        self.y = "Y" in color.upper()


    def penaltyOne(self):
        row_penalty = 0
        for i in range(25):
            c = getRowData(i, self.qr)
            prev = -1
            total = 1
            for j in range(25):
                if (c[j] == prev):
                    total += 1
                    if (total == 5):
                        row_penalty += 3
                    elif (total > 5):
                        row_penalty += 1
                else:
                    total = 1
                    prev = c[j]
        column_penalty = 0
        for i in range(25):
            c = getColumnData(i, self.qr)
            prev = -1
            total = 1
            for j in range(25):
                if (c[j] == prev):
                    total += 1
                    if (total == 5):
                        column_penalty += 3
                    elif (total > 5):
                        column_penalty += 1
                else:
                    total = 1
                    prev = c[j]
        # print("Penalty 1:", (row_penalty + column_penalty))
        return (row_penalty + column_penalty)



    def penaltyTwo(self):
        penalty = 0
        for i in range(24):
            for j in range(24):
                if ((self.qr.getpixel((i, j)) == self.qr.getpixel((i+1, j)))
                    and (self.qr.getpixel((i, j)) == self.qr.getpixel((i, j+1)))
                    and (self.qr.getpixel((i, j)) == self.qr.getpixel((i+1, j+1)))):
                    penalty += 3
        # print("Penalty 2:", penalty)
        return penalty
                


    def penaltyThree(self):
        finder_pattern_left = "00001011101"
        finder_pattern_right = "10111010000"
        row_penalty = 0
        for i in range(25):
            c = getRowData(i, self.qr)
            row_penalty += (40 * (c.count(finder_pattern_left) + c.count(finder_pattern_right)))

        column_penalty = 0
        for i in range(25):
            c = getColumnData(i, self.qr)
            column_penalty += (40 * (c.count(finder_pattern_left) + c.count(finder_pattern_right)))
        # print("Penalty 3:", (row_penalty + column_penalty))
        return (row_penalty + column_penalty)



    def penaltyFour(self):
        white_squares = 0
        for i in range(25):
            for j in range(25):
                if ((int(self.qr.getpixel((i, j))[0]/128)==1)
                    and (int(self.qr.getpixel((i, j))[1]/128)==1)
                    and (int(self.qr.getpixel((i, j))[2]/128)==1)):
                    white_squares += 1
        black_squares = 625 - white_squares
        percentage_of_black_squares = int((black_squares/625)*100)
        l = int(abs(int(percentage_of_black_squares/5)*5-50)/5)
        u = int(abs(int(percentage_of_black_squares/5)*5+5-50)/5)
        penalty = min(l, u)*10
        # print("Penalty 4:", penalty)
        return penalty



    def penalty(self, qr):
        self.qr = qr.copy().crop((4, 4, 29, 29))
        penalty = 0
        penalty += self.penaltyOne()
        penalty += self.penaltyTwo()
        penalty += self.penaltyThree()
        penalty += self.penaltyFour()
        return penalty




def mask(qr, color, base_frame_text):
    # masks = {}
    qrPenaltyCalculator = PenaltyCalculator(color)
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
    # print(color, penaltys, penaltys.index(min(penaltys)))
    # best_mask[1].show()
    return best_mask[0]

        
