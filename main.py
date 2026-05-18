from calculadora import Calculadora

calc = Calculadora()

print("=== CALCULADORA ===")

print("Soma:", calc.soma(5, 2))
print("Subtração:", calc.subtracao(10, 3))
print("Multiplicação:", calc.multiplicacao(4, 2))
print("Divisão:", calc.divisao(10, 2))
print("Divisão por zero:", calc.divisao(10, 0))
print("Potência:", calc.potencia(2, 3))