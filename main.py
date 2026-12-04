from nanpy import ArduinoApi
from nanpy import SerialManager
from time import *
from pymata4 import pymata4
import sys

carte = pymata4.Pymata4()
connection = SerialManager(device='COM8')

a = ArduinoApi(connection=connection)
a.pinMode(13, a.OUTPUT)

while True:
    a.digitalWrite(13, a.HIGH)
    sleep(1)
    a.digitalWrite(13, a.LOW)
    sleep(1)



