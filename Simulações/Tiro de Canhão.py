import math
import csv
import matplotlib.pyplot as plt

# Entrada de dados
v0 = int(input("Me de a velocidade inicial -> de 1 a 30: "))
angulo = int(input("Me de o angulo em graus: "))
gravidade = 9.8
anguloEmRadianos = math.radians(angulo)

diametro = float(input("Me de o diametro em metros: "))
massa = float(input("Me dê a massa: "))

# Parâmetros do projétil e do ar CORRIGIDO
Cd = float(input("Coeficiente de Arrasto: "))
densidadeAr = 1.225  # kg/m³ (densidade do ar ao nível do mar)
area = math.pi * (diametro / 2) ** 2

dt = 0.001 #quanto menor maior a precisão
t = 0.0
x, y = 0.0, 0.0
vx = v0 * math.cos(anguloEmRadianos)
vy = v0 * math.sin(anguloEmRadianos)

tempos = []
xs = []
ys = []
axs = []
ays = []

# Simulação da resistência do ar
while y >= 0:  # enquanto não atingiu o solo
    v = math.sqrt(vx ** 2 + vy ** 2)

    # Força de arrasto
    Fd = 0.5 * Cd * densidadeAr * area * v ** 2

    # Acelerações
    if v > 0:  # evitar que divida por zero
        ax = -(Fd / massa) * (vx / v)
        ay = -gravidade - (Fd / massa) * (vy / v)
    else:
        ax, ay = 0, -gravidade

    # Atualiza velocidades
    vx += ax * dt
    vy += ay * dt

    # Atualiza posições
    x += vx * dt
    y += vy * dt

    # Armazena valores sem arredondar
    tempos.append(t)
    xs.append(x)
    ys.append(y)
    axs.append(ax)
    ays.append(ay)

    t += dt

    # Para quando realmente atingir o solo
    if y < 0:
        break

# Gera o arquivo CSV com valores arredondados apenas na saída
with open("trajetoria_canhao_com_ar.csv", mode="w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["tempo", "distancia", "altura", "ax", "ay"])
    for tempo, x, y, ax, ay in zip(tempos, xs, ys, axs, ays):
        escritor.writerow([
            round(tempo, 2),
            round(x, 2),
            round(max(0, y), 2),  # garante que altura não seja negativa
            round(ax, 4),
            round(ay, 4)
        ])

# Cria o gráfico
plt.plot(xs, ys, label=f"Disparo {v0} m/s @ {angulo}° com resistência do ar")
plt.title("Trajetória do Projétil (com resistência do ar)")
plt.xlabel("Distância (m)")
plt.ylabel("Altura (m)")
plt.grid(True)
plt.legend()
plt.show()

# Exibe alguns resultados
print(f"\nResultados:")
print(f"Alcance máximo: {round(max(xs), 2)} metros")
print(f"Altura máxima: {round(max(ys), 2)} metros")
print(f"Tempo total: {round(t, 2)} segundos")