def hitung(expr):
    
    expr = expr.replace(" ", "").replace(",", ".")

    try:
        
        operator = None
        for op in "+-*/":
           
            if op == "-" and expr[0] == "-":
                continue
            
            if op == "+" and expr[0] == "+":
                continue
            if op in expr:
                operator = op
                break

        if not operator:

            hasil = float(expr)
        else:

            if (expr[0] == "-" or expr[0] == "+") and operator in "+-":
               
                tanda = -1 if expr[0] == "-" else 1
                expr_rest = expr[1:]
                a_str, b_str = expr_rest.split(operator)
                a = tanda * float(a_str)
                b = float(b_str)
            else:
                a_str, b_str = expr.split(operator)
                a = float(a_str)
                b = float(b_str)

            
            if operator == "+":
                hasil = a + b
            elif operator == "-":
                hasil = a - b
            elif operator == "*":
                hasil = a * b
            elif operator == "/":
                if b == 0:
                    return "Error: tidak bisa membagi dengan nol!"
                hasil = a / b


        if hasil.is_integer():
            return str(int(hasil))
        else:
            return str(hasil).replace(".", ")

    except:
        return "Input tidak valid!"



print("=== Kalkulator Lengkap Dega And Putra ===")
print("Contoh input: -5+2,5, +4*2, 10/2, -3,5+1")
ekspresi = input("Masukkan perhitungan: ")

hasil = hitung(ekspresi)
print("Hasil:", hasil)
