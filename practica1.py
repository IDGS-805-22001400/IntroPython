a = 3
b = 4
x = 0
resultado = 0
tem = ""

while x < b:
    resultado += a
    tem += str(a)

    x += 1
    if x < b:
       tem += "+"

print("salida: {}={}".format(tem, resultado))