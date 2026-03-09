import serial
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ⚠️ Vérifie le port série de ton ESP32
ser = serial.Serial('COM4', 115200, timeout=1)


passages = []  # liste des passages
x_labels = []  # numéros des passages

# Fonction pour mettre à jour le graphique
def update(frame):
    line =ser.readline().decode().strip()
    print(line)
    if line.isdigit():  # Vérifie si c'est un nombre
        passages.append(int(line))
        x_labels.append(len(passages))
        plt.cla()  # Efface le graphique
        plt.bar(x_labels, passages, color='orange')
        plt.xlabel("Nombre de passage")
        plt.ylabel("Compteur")
        plt.title("Passages du train en temps réel")
        plt.tight_layout()

# Animation
ani = FuncAnimation(plt.gcf(), update, interval=1000)
plt.show()