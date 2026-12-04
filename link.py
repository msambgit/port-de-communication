import serial


portserie = serial.Serial('COM8', baudrate=9600, timeout=2)
fichier = open('base_arduino.txt', 'a+')

for i in range(1, 13):
    while (True):
        donnees_arduino = portserie.readline().decode()
        print(donnees_arduino)
        fichier.write(donnees_arduino)
    fichier.close()

