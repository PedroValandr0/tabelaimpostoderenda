sal = float(input("Qual seu salario?"))

if sal <= 2428.80:
    ir = 0
    print("Isento")
elif sal >=2428.81 and sal <=2826.65:
    ir = sal * 0.075
elif sal >= 2826.66 and sal <=3751.05:
    ir = sal * 0.15
elif sal >= 3751.06 and sal <=4664.68:
    ir = sal * 0.225
else:
    ir = sal * 0.275 

sal_liq = sal - ir    
print(f"IR ={ir:.2f}")
print(f"Salario liquido ={sal_liq: .2f}")

        