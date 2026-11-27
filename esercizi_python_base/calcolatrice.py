num1 = float(input("Inserisci il primo numero: "))
num2 = float(input("Inserisci il secondo numero: "))
operazione = input("Scegli l'operazione (+, -, *, /): ")

if operazione == "+":
    print("Risultato:", num1 + num2)
elif operazione == "-":
    print("Risultato:", num1 - num2)
elif operazione == "*":
    print("Risultato:", num1 * num2)
elif operazione == "/":
    if num2 != 0:
        print("Risultato:", num1 / num2)
    else:
        print("Errore: non puoi dividere per zero!")
else:
    print("Errore: non puoi dividere per zero!")