num1 =[2,4,6,8,10]
num2 =[1,3,5,7,9]

tex1 =["susana","miguel","santiago","pedro"]
tex2 =["rojo","anaranjado", "amarillo","azul"]

print("numeros:")
for x in num1:
    print(x)

    print("textos:")
    for y in tex1:
        print(y)

        print("segundo arreglo numerico:")
        for i in range(len(num2)):
            print(num2[i])

            print("segundo arreglo textual:")
            for i in range(len(tex2)):
                print(tex2[i])