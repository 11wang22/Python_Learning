Prompt = "\nPlease enter the Hex Code of color"
Prompt += "\n(Enter 'q' when you are finished.)\n"

while True:
    """输入16进制下的颜色代码"""
    Hex = input(Prompt)
    Hex.rstrip()
    Hex.upper()

    """计算字符串长度并对相关变量进行初始化"""
    length = len(Hex)
    n = length % 2
    m = Hex[0]
    numbers = list(range(1, int(length / 2) + 1))
    dec_number = []
    float_number = []
    number = []
    temp = []

    if Hex == 'q':
        """退出"""
        break
    else:
        """针对输入的字符串进行判断"""
        if n == 1 and m == '#':
            Hex = Hex[1:]
        elif n == 1 and m != '#':
            print("The Hex Code of color is wrong")
        elif n == 0 and m == '#':
            print("The Hex Code of color is wrong")
        else:
            Hex = Hex

        """进行数值变换"""
        i = 0
        for number in numbers:
            temp = Hex[i:i+2]
            dec_number.append(int(temp, 16))
            i += 2

        for number in dec_number:
            number = round(number / 255, 4)
            float_number.append(number)

        print(dec_number)
        print(float_number)
