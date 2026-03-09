import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
import time

# X : 24 heures du jour
heures = list(range(24))

# Y : nombre de passages par heure (initialisé à 0)
passages_par_heure = [0]*24

# Fonction pour simuler le passage d'un train
def simulate_passage():
    # On simule un train qui passe et incrémente l'heure actuelle
    current_hour = random.randint(0, 23)  # on choisit une heure aléatoire pour simuler
    passages_par_heure[current_hour] += 1


# Fonction de mise à jour du graphique
def update(frame):
    simulate_passage()  # simule un passage
    plt.cla()           # efface le graphique précédent
    plt.bar(heures, passages_par_heure, color='orange')
    plt.xlabel("Heure du jour")
    plt.ylabel("Nombre de passages")
    plt.title("Nombre de passages du train par heure (simulation temps réel)")
    plt.xticks(heures)
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()

# Création de l'animation
ani = FuncAnimation(plt.gcf(), update, interval=3000)  # mise à jour toutes les 0,5 sec
plt.show()