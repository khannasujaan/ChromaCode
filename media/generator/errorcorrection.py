

class GaloisField:

    #the index of the element is Galois Field log
    #the element of the index is Galois Field anti-log
    anti_log_table = [1, 2, 4, 8, 16, 32, 64, 128, 29, 58, 116, 232, 205, 135, 19, 38, 76, 152, 45, 90, 
                    180, 117, 234, 201, 143, 3, 6, 12, 24, 48, 96, 192, 157, 39, 78, 156, 37, 74, 148, 
                    53, 106, 212, 181, 119, 238, 193, 159, 35, 70, 140, 5, 10, 20, 40, 80, 160, 93, 186, 
                    105, 210, 185, 111, 222, 161, 95, 190, 97, 194, 153, 47, 94, 188, 101, 202, 137, 15, 
                    30, 60, 120, 240, 253, 231, 211, 187, 107, 214, 177, 127, 254, 225, 223, 163, 91, 182, 
                    113, 226, 217, 175, 67, 134, 17, 34, 68, 136, 13, 26, 52, 104, 208, 189, 103, 206, 129, 
                    31, 62, 124, 248, 237, 199, 147, 59, 118, 236, 197, 151, 51, 102, 204, 133, 23, 46, 92, 
                    184, 109, 218, 169, 79, 158, 33, 66, 132, 21, 42, 84, 168, 77, 154, 41, 82, 164, 85, 170, 
                    73, 146, 57, 114, 228, 213, 183, 115, 230, 209, 191, 99, 198, 145, 63, 126, 252, 229, 215, 
                    179, 123, 246, 241, 255, 227, 219, 171, 75, 150, 49, 98, 196, 149, 55, 110, 220, 165, 87, 
                    174, 65, 130, 25, 50, 100, 200, 141, 7, 14, 28, 56, 112, 224, 221, 167, 83, 166, 81, 162, 
                    89, 178, 121, 242, 249, 239, 195, 155, 43, 86, 172, 69, 138, 9, 18, 36, 72, 144, 61, 122, 
                    244, 245, 247, 243, 251, 235, 203, 139, 11, 22, 44, 88, 176, 125, 250, 233, 207, 131, 27, 
                    54, 108, 216, 173, 71, 142, 1]
    


    def antiLog(self, n):
        # n = -1 will be used to tell that the coeff doesnt exists yet, so if u read it, treat it as zero
        if n == -1:
            return 0
        else:
            return self.anti_log_table[n]

    def antiLogArray(self, a):
        b = []
        for n in a:
            b.append(self.antiLog(n))
        return b
    


    def log(self, n):
        return self.anti_log_table.index(n)
    
    def logArray(self, a):
        b = []
        for n in a:
            if n == 0:
                b.append(-1)
            else:
                b.append(self.log(n))
        return b



class ArrayTransform:

    g = GaloisField()

    def arrayAdd(self, a, n):
        b = []
        for i in range(len(a)):
            b.append((a[i]+n)%255)
        return b
    

    def arrayXOR(self, mp, gp):
        for i in range(len(gp)):
            if ((self.g.antiLog(gp[i])^self.g.antiLog(mp[i])) == 0):
                mp[i] = -1
            else:
                mp[i] = self.g.log((self.g.antiLog(gp[i])^self.g.antiLog(mp[i])))

    # pops all the '-1' elements in the start after an XOR opperation
    def arrayClear(self, mp):
        while (mp[0] == -1):
            mp.pop(0)

        
def longDivision(mp, orignal_gp):
    T = ArrayTransform()
    g = GaloisField()
    while (len(mp) > (len(orignal_gp)-1)):
        gp = orignal_gp.copy()
        # print(mp, gp)
        gp = T.arrayAdd(gp, (mp[0]<gp[0])*256+mp[0]-gp[0])
        # print(g.antiLogArray(mp), g.antiLogArray(gp), ((mp[0]<gp[0])*256+mp[0]-gp[0]))
        T.arrayXOR(mp, gp)
        # print(mp)
        mp.pop(0)
        T.arrayClear(mp)
        # print(g.antiLogArray(mp))
        # print("----------------", len(mp), len(orignal_gp)-1, "--------------")
    while (len(mp) != 16):
        mp.insert(0, -1)
    
    return g.antiLogArray(mp)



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

        



def messagePolynomial(data):
    message_polynomial = []
    g = GaloisField()
    for i in range(int(len(data)/8)):
        message_polynomial.append(int(data[8*i])*128 + int(data[8*i+1])*64 
                          + int(data[8*i+2])*32 + int(data[8*i+3])*16 
                          + int(data[8*i+4])*8 + int(data[8*i+5])*4 
                          + int(data[8*i+6])*2 + int(data[8*i+7])*1)
    # print("Message Polynomial : ", end = "")
    # for i in message_polynomial:
    #     print(i, end= " ")
    # print()
    message_polynomial = g.logArray(message_polynomial)
    for i in range(16):
        message_polynomial.append(-1)

    generator_polynomial = [0, 120, 104, 107, 109, 102, 161, 76, 3, 91, 191, 147, 169, 182, 194, 225, 120]
    # print("Message Polynomial : ", end = "")
    # for i in message_polynomial:
    #     print(i, end= " ")
    # print()
    return (longDivision(message_polynomial, generator_polynomial))




def errorCorrectionBits(data):
    errorcorrection = ""
    EC_numbers = messagePolynomial(data)
    # print("Error correction: ", end="")
    for i in EC_numbers:
        # print(i, end=" ")
        errorcorrection += intToBytes(i)
    # print()
    return (errorcorrection)


#--------------------VERSION FORMAT INFO------------------------

def stripLeft(data):
    while(len(data)>10):
        if data[0] == '0':
            data = data[1:]
        else:
            break
    return data



def XOR(a, b="10100110111"):
    c = ""
    for i in range(len(a)):
        if (i < len(b)):
            c += str(int(a[i])^int(b[i]))
        else:
            c += a[i]
    return c



def formatVersion(mask, M = "00"):
    data = M + mask + "0000000000"
    data = stripLeft(data)
    while (len(data) > 10):
        data = XOR(data)
        data = stripLeft(data)
    data = M + mask + data
    data = XOR(data, "101010000010010")
    return data
