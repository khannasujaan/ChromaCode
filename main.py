from PIL import Image
from media.generator.mask import mask
from media.generator.merge import makeMergedQR
from media.generator.qrgen import makeQR
from media.reader.readqr import getInfo, getQrs

file_qr_base = open("media/helper/baseframe.txt", "r")
#variable "base_frame_text" stores the text file "baseframe.txt"
base_frame_text = file_qr_base.readlines()


def chromaCodeGenerator(encode_text, path = "media/qr"):
    
    qr_cya = makeQR(encode_text[0:int(len(encode_text)/3)], base_frame_text, "C")
    qr_mag = makeQR(encode_text[int(len(encode_text)/3):int(len(encode_text)/3*2)], base_frame_text, "M")
    qr_yel = makeQR(encode_text[int(len(encode_text)/3*2):], base_frame_text, "Y")
    # qr_cya.show()
    # qr_mag.show()
    # qr_yel.show()
    qr_cya = mask(qr_cya, "C", base_frame_text)
    qr_mag = mask(qr_mag, "M", base_frame_text)
    qr_yel = mask(qr_yel, "Y", base_frame_text)
    # qr_cya.show()
    # qr_mag.show()
    # qr_yel.show()
    qr_mixed = makeMergedQR(qr_cya, qr_mag, qr_yel, base_frame_text)
    qr_mixed.save(path+"/qr_final.png")
    qr_mixed.show()
    return qr_mixed



def chromaCodeReader(qr_mixed):
    qr_cya, qr_mag, qr_yel = getQrs(qr_mixed)
    data_cya = getInfo(qr_cya, base_frame_text)
    data_mag = getInfo(qr_mag, base_frame_text)
    data_yel = getInfo(qr_yel, base_frame_text)
    data = data_cya + data_mag + data_yel
    return data



if __name__ == "__main__":
    menu_message = '''Which feature would you like to use: 
    0. Exit
    1. Generate ChromaCode for a given string
    2. Scan a ChromaCode'''
    print("ChromaCode is a type of QR code which has colours to store thrice the amount of data than an ordinary QR code of same size.\n(Note: Maximum 78 charecters can be stored in a ChromaCode.)")
    while True:
        print(menu_message)
        ch = input()

        if (ch == "0"):
            print("Exitting...")
            break
        elif (ch == "1"):
            text = input("Enter the string to be encoded into a ChromaCode : ")
            path = input("Enter absolute path for the directory to save the ChromaCode (press enter for default path): ")
            if (path == ""):
                chromaCodeGenerator(text)
                print("Saved the ChromaCode at \"media/qr/qr_final.png\"")
            else:
                try:
                    chromaCodeGenerator(text, path)
                    print(f"Saved the ChromaCode at \"{path}\"")
                except:
                    print("\n\033[31mWrong path\033[00m\n")
        elif (ch == "2"):
            path = input("Enter absolute path for the png image of ChromaCode to be scanned (press enter for default path): ")
            if (path == ""):
                path = "media/qr/qr_final.png"
            try:
                message = chromaCodeReader(Image.open(path))
                print("\nThe data stored in ChromaCode is\033[01;34m", message, "\n\033[00m")
            except:
                print("\n\033[31mWrong path \033[00m\n")
        else:
            print("Please, enter a valid choice")

