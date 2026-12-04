from pymata4 import pymata4
import sys
import time

carte = pymata4.Pymata4()

delai = 5
port = 7

try:
    carte.set_pin_mode_dht(pin_number=7, sensor_type=22)
    time.sleep(1)
    while True:
        vals = carte.dht_read(port)
        humid = vals[0]
        tempe = vals[1]
        heure = time.strftime("%H:%M:%S", time.localtime())
        print(f"Humidité: {humid} ; Température: {tempe} ;"
              f" Heure locale: {heure}")
        time.sleep(delai)
except KeyboardInterrupt:
    carte.shutdown()
    sys.exit(0)







