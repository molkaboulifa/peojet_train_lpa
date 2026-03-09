from machine import Pin, PWM
from hcsr04 import HCSR04
import dht 
from time import sleep
#from servo import Servos

r=Pin(32,Pin.OUT)#orange- vert+
v=Pin(25,Pin.OUT)#gris- blanc+
buzzer=Pin(27,Pin.OUT)
capteur=Pin(33,Pin.OUT)
t=dht.DHT11(capteur)
d_capt_arrive=HCSR04(trigger_pin=13,echo_pin=12,echo_timeout_us=10000)
d_capt_depart=HCSR04(trigger_pin=26,echo_pin=34,echo_timeout_us=10000)
nb_passage_train=0

# Pin du servo
servo_pin = Pin(14)

# PWM pour contrôler le servo
pwm = PWM(servo_pin, freq=50)

# Fonction pour positionner le servo
def set_angle_moteur(angle):
    duty = int((angle / 180) * 75 + 40)
    pwm.duty(duty)

def set_initial_state():
    r.off()
    v.on()
    set_angle_moteur(0)

def mesure_temperature_humidity():
    t.measure()
    temperature=t.temperature()
    humidite=t.humidity()
    print("température ambiante: " ,temperature)
    if temperature<25:
        print("Il fait froid!❄🥶​⛄​")
    else:
        print("Il fait chaud!🥵​🌡​🔥​")
    if humidite>70:
        print("N'oubliez pas vos parapluies!Risque de pluie!☔​🌧")
    else:
        print("Vous êtes en securité!☀​⛅​")
        
def detect_train():
    global nb_passage_train
    distance_arrive=d_capt_arrive.distance_cm()#rouge
    distance_depart=d_capt_depart.distance_cm()
    if distance_arrive<20:
        #buzzer.on()
        r.on()
        v.off()
        set_angle_moteur(90)
        nb_passage_train=nb_passage_train + 1
        print(nb_passage_train)#envoie de valeur au dashboard
        print("Attention! Un train arrive, la barrière se ferme!⛔️🚊")
        
    if distance_depart<20:
        #buzzer.off()
        r.off()
        v.on()
        set_angle_moteur(0)
        print("Le train est passé, la route est libre! ✅")
        
        
        

#programme principal
set_initial_state()
while True:
    #mesure_temperature_humidity()
    detect_train()
    sleep(1)
    
    





