from ..generator.errorcorrection import XOR, dividesPerfectly


def flipThisIndex(n, a, b = -1, c = -1):
    n = list(n)
    k = len(n)
    n[k - 1 - a] = str(1 - int(n[k - 1 - a]))
    if (b != -1):
        n[k - 1 - b] = str(1 - int(n[k - 1 - b]))
    if (c != -1):
        n[k - 1 - c] = str(1 - int(n[k - 1 - c]))
    n = ''.join(n)
    return n




def oneBitErrorCheck(remainder1, remainder2, unmasked1, unmasked2):
    one_bit_errors =  ["0000000001", "0000000010", "0000000100", "0000001000", "0000010000", "0000100000",
                       "0001000000", "0010000000", "0100000000", "1000000000", "0100110111", "1001101110",
                       "0111101011", "1111010110", "1010011011"]
    for i in range(15):
        if (XOR(remainder1, one_bit_errors[i]) == "0000000000"):
            return XOR(unmasked1, flipThisIndex("000000000000000", i))
        if (XOR(remainder2, one_bit_errors[i]) == "0000000000"):
            return XOR(unmasked2, flipThisIndex("000000000000000", i))
    return "-1"


def twoBitErrorCheck(remainder1, remainder2, unmasked1, unmasked2):
    one_bit_errors =  ["0000000001", "0000000010", "0000000100", "0000001000", "0000010000", "0000100000", 
                       "0001000000", "0010000000", "0100000000", "1000000000", "0100110111", "1001101110", 
                       "0111101011", "1111010110", "1010011011"]
    for i in range(15):
        for j in range(i+1, 15):
            if (XOR(XOR(remainder1, one_bit_errors[i]), one_bit_errors[j]) == "0000000000"):
                return XOR(unmasked1, flipThisIndex("000000000000000", i, j))
            if (XOR(XOR(remainder2, one_bit_errors[i]), one_bit_errors[j]) == "0000000000"):
                return XOR(unmasked2, flipThisIndex("000000000000000", i, j))
    return "-1"


def threeBitErrorCheck(remainder1, remainder2, unmasked1, unmasked2):
    one_bit_errors =  ["0000000001", "0000000010", "0000000100", "0000001000", "0000010000", "0000100000", 
                       "0001000000", "0010000000", "0100000000", "1000000000", "0100110111", "1001101110", 
                       "0111101011", "1111010110", "1010011011"]
    for i in range(15):
        for j in range(i+1, 15):
            for k in range(j+1, 15):
                if (XOR(XOR(XOR(remainder1, one_bit_errors[i]), one_bit_errors[j]), one_bit_errors[k]) == "0000000000"):
                    return XOR(unmasked1, flipThisIndex("000000000000000", i, j, k))
                if (XOR(XOR(XOR(remainder2, one_bit_errors[i]), one_bit_errors[j]), one_bit_errors[k]) == "0000000000"):
                    return XOR(unmasked2, flipThisIndex("000000000000000", i, j, k))
    return "-1"
    


def BCH(format1, format2):

    unmasked_format1 = XOR(format1, "101010000010010")
    unmasked_format2 = XOR(format2, "101010000010010")

    remainder_by_generator1 = dividesPerfectly(unmasked_format1)
    remainder_by_generator2 = dividesPerfectly(unmasked_format2)

    if (remainder_by_generator1 == "0000000000"):
        return unmasked_format1
    elif (remainder_by_generator2 == "0000000000"):
        return unmasked_format2
    else:
        one_bit_run = oneBitErrorCheck(remainder_by_generator1, remainder_by_generator2, unmasked_format1, unmasked_format2)
        if (one_bit_run == "-1"):
            two_bit_run = twoBitErrorCheck(remainder_by_generator1, remainder_by_generator2, unmasked_format1, unmasked_format2)
            if (two_bit_run == "-1"):
                three_bit_run = threeBitErrorCheck(remainder_by_generator1, remainder_by_generator2, unmasked_format1, unmasked_format2)
                if (three_bit_run == "-1"):
                    return None
                else:
                    return three_bit_run
            else:
                return two_bit_run
        else:
            return one_bit_run
            



