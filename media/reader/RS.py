from ..generator.errorcorrection import GaloisField, ArrayTransform, intToBytes


def findSyndromes(data_bytes):
    c_x = []
    for i in range(int(len(data_bytes)/8)):
        c_x.append(int(data_bytes[8*i])*128 + int(data_bytes[8*i+1])*64 
                          + int(data_bytes[8*i+2])*32 + int(data_bytes[8*i+3])*16 
                          + int(data_bytes[8*i+4])*8 + int(data_bytes[8*i+5])*4 
                          + int(data_bytes[8*i+6])*2 + int(data_bytes[8*i+7])*1)
    # for i in c_x:
    #     print(i, end= ", ")
    # print()

    g = GaloisField()
    syndromes = []
    for i in range(16):
        syndromes.append(0)
        for j in range(44):
            syndromes[i] ^= g.multiply(c_x[43-j], (g.inv(g.alphaToMinusI(i, j))))

    return syndromes, c_x


def polynomialXor(f, g):
    h = []
    if (len(f) >= len(g)):
        for i in range(len(f)):
            h.insert(0, f[len(f) - 1 - i] ^ (i < len(g)) * g[len(g) - 1 - i])
    else:
        for i in range(len(g)):
            h.insert(0, g[len(g) - 1 - i] ^ (i < len(f)) * f[len(f) - 1 - i])
    return h



def xorArray(tuple):
    xor = 0
    for i in tuple:
        xor ^= i
    return xor



def polynomialIntoXpowerM(B, m):
    D = B.copy()
    for _ in range(m):
        D.append(0)
    return D


def polynomialMultiply(S, C, L):
    # f.g moded by 2L
    # f and g are like x power increases as the list go on
    phi = [0] * (2*L)
    g = GaloisField()
    t = ArrayTransform()
    for i in range(len(C)):
        for j in range(len(S)):
            if not (i + j >= (2*L)):
                phi[i+j] ^= g.multiply(C[i], S[j])
    return phi


def berlekampMasseyAlgo(syndromes):
    C = [1]
    B = [1]
    L = 0
    m = 1
    b = 1
    g = GaloisField()
    t = ArrayTransform()
    # print("C(x) =", C, "\nB(x) =", B, "\nL =", L, "\nm =", m, "\nb =", b)
    # print("-----------------------------")
    for i in range(16):
        d = xorArray([g.multiply(syndromes[i - _], C[len(C) - 1 - _]) for _ in range(len(C))])
        # print("d =", d)
        if (d != 0):
            T = C
            # print(C, t.arrayMultiply(polynomialIntoXpowerM(B, m), g.multiply(d, g.inv(b))))
            C = polynomialXor(C, t.arrayMultiply(polynomialIntoXpowerM(B, m), g.multiply(d, g.inv(b))))
            if (2*L <= i):
                # print("increase L, update B(x) as 2*L <= i")
                L = i + 1 - L
                B = T
                b = d
                m = 1
            else:
                # print("only increment m as 2*L > i")
                m += 1

        else:
            m += 1
    #     print("C(x) =", C, "\nB(x) =", B, "\nL =", L, "\nm =", m, "\nb =", b)
    #     print("-----------------------------")
    # print(C)
    return C



        
def chienSearch(C):
    n = 44
    error_positions = []
    g = GaloisField()
    for i in range(n):
        res = 0
        for j in range(len(C)):
            res ^= g.multiply(g.alphaToMinusI(i, len(C)-1-j), C[j])
        if (res == 0):
            error_positions.append(i)

    # for i in range(len(error_positions)):
    #     error_positions[i] = 43 - error_positions[i]

    return(error_positions)



def forneyAlgo(syndromes, C, error_pos):
    L = len(error_pos)
    synd_moded = syndromes[:2*L-1]
    synd_moded.insert(0, 0)
    phi = polynomialMultiply(synd_moded, C[::-1], L)
    # print(C[::-1], synd_moded)
    # print(phi)
    return phi


def formalDerivativeOfCx(C):
    phi = [0] * len(C)
    for i in range(len(C)):
        if not (i % 2 == 0):
            phi[i-1] = C[i]
    return phi


def forneysFormula(data_ints, C_dash, phi, positions):
    g = GaloisField()
    # print("C_dash =", C_dash)
    # print("phi =", phi)
    X = [g.inv(g.alphaToMinusI(l, 1)) for l in positions]

    for i in range(len(positions)):
        phi_at_alpha_to_i = 0
        for j in range(len(phi)):
            temp = g.inv(g.alphaToMinusI(positions[i], j))
            phi_at_alpha_to_i ^= g.multiply(g.inv(temp), phi[j])
        phi_at_alpha_to_i = g.multiply(phi_at_alpha_to_i, g.inv(g.alphaToMinusI(positions[i], 1)))

        C_temp= []
        for j in range(len(X)):
            if j != i:
                C_temp.append(1^ g.multiply(g.inv(X[i]), X[j]))
            #     print(f"gf_mul(Xi_inv, X[j]) = {g.multiply(g.inv(X[i]), X[j])}")
            # print(f"C_temp = {C_temp}")

        C_dash_at_alpha_to_i = 1
        for j in C_temp:
            C_dash_at_alpha_to_i = g.multiply(C_dash_at_alpha_to_i, j)
            # print(f"C_dash_at_aphi_to_i = {C_dash_at_alpha_to_i}")

        correction = g.multiply(phi_at_alpha_to_i, g.inv(C_dash_at_alpha_to_i))
        data_ints[43 - positions[i]] ^= correction
        # print(correction)

    return data_ints


def dataIntToBytes(data_ints):
    data = ""
    for i in data_ints:
        data += intToBytes(i)
    return data



def RSErrorCorrection(data):
    syndromes, data_ints = findSyndromes(data)
    # print("Data =", data, "\nData ints =", data_ints, "\nSyndromes =", syndromes)
    if (syndromes == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]):
        return data
    else: 
        C = berlekampMasseyAlgo(syndromes)
        # print("C(x) =", C)
        error_locations = chienSearch(C)
        phi = forneyAlgo(syndromes, C, error_locations)
        Cderivative = formalDerivativeOfCx(C[::-1])
        # print(syndromes, C, error_locations, Cderivative)
        data_ints = forneysFormula(data_ints, Cderivative, phi, error_locations)
        return dataIntToBytes(data_ints)




if __name__ == "__main__":
    data = "0100000001000110100001100001011010000111000100001110110000010001111011000001000111101100000100011110110000011001111011000001000111101100000100011110110000010001111011000001000111101100000100011110111000010001111011000001000101100110000111101010010100001000000011010111010001000111100110110110100001101000010111011000001100000111111000001101110001101000"
    print(RSErrorCorrection(data))

