import tkinter as tk
import serial

port = 'COM5'
baudrate = 9600

ser = serial.Serial(port, baudrate)

def encender_led():
    ser.write(b'a')
    print("LED apagado")

def apagar_led():
    ser.write(b'b')
    print("Led encendido")

ventana = tk.Tk()
ventana.title("Actividad 07 - Encendido de LED")

boton_encender = tk.Button(ventana, text="Apagar LED", command=encender_led)
boton_encender.pack(pady=15)

boton_apagar = tk.Button(ventana, text="Encender LED", command=apagar_led)
boton_apagar.pack(pady=15)

ventana.mainloop()
ser.close()