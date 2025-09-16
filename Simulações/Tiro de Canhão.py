import math
import csv
import matplotlib.pyplot as plt


v0 = int(input("Me de a velocidade inicial -> de 1 a 30: "))
angulo = int(input("Me de o angulo em graus: "))
gravidade = 9.8
anguloEmRadianos = math.radians(angulo)
tempoDeVoo = 2 * v0 * math.sin(anguloEmRadianos) / gravidade

tempos = []
xs = []
ys = []

dt = 0.1
t = 0


diametro = int(input("Me de a diametro em metros: "))
volume = (4/3)*3.14*((diametro/2)**3)
massa = int(input("Me dê a massa: "))
densidadeDoFluido = massa/volume




while t <= tempoDeVoo:
    x = v0 * math.cos(anguloEmRadianos) * t
    y = v0 * math.sin(anguloEmRadianos) * t - 0.5 * gravidade * t ** 2
    tempos.append(round(t, 2))
    xs.append(round(x, 2))
    ys.append(round(y, 2))
    t += dt

#Gera o arquivo CSV
with open("trajetoria_canhao.csv", mode="w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["tempo", "distancia", "altura"])  # cabeçalho
    for tempo, x, y in zip(tempos, xs, ys):
        escritor.writerow([tempo, x, y])

# Cria o gráfico
plt.plot(xs, ys, label=f"Disparo {v0} m/s @ {angulo}°")
plt.title("Trajetória do Projétil (sem resistência do ar)")
plt.xlabel("Distância (m)")
plt.ylabel("Altura (m)")
plt.grid(True)
plt.legend()
plt.show()
