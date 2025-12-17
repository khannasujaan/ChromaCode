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
            &(int(qr.getpixel((j, i))[1]/128)==1)
            &(int(qr.getpixel((j, i))[2]/128)==1)):
            data += "0"
        else:
            data += "1"
    return data

def getColumnData(i, qr):
    data = ""
    for j in range(25):
        if ((int(qr.getpixel((i, j))[0]/128)==1)
            &(int(qr.getpixel((i, j))[1]/128)==1)
            &(int(qr.getpixel((i, j))[2]/128)==1)):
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
                    &(self.qr.getpixel((i, j)) == self.qr.getpixel((i, j+1)))
                    &(self.qr.getpixel((i, j)) == self.qr.getpixel((i+1, j+1)))):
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
                    &(int(self.qr.getpixel((i, j))[1]/128)==1)
                    &(int(self.qr.getpixel((i, j))[2]/128)==1)):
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












