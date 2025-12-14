from PIL import ImageDraw, Image
file_qr_base = open("media/helper/baseframe.txt", "r")
base_frame_text = file_qr_base.readlines()


def drawBaseFrame(base_frame_text, qr):
    for i in range(33):
        for j in range(0, 65, 2):
            if (base_frame_text[i][j] == '0'):
                qr.putpixel((int(j/2), i),(255, 255, 255))
            elif (base_frame_text[i][j] == '1'):
                qr.putpixel((int(j/2), i),(0, 0, 0))

encode_text = "www.github.com/khannasujaan"

qr = Image.new("RGB", (33, 33), "cyan")
draw = ImageDraw.Draw(qr)
drawBaseFrame(base_frame_text, qr)
qr.show()