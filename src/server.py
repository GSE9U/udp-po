import socket
import time

#Declaración de variables
IP_SERVER = "127.0.0.1"
PORT_SERVER = 5004

# Se crea un socket para recibir (servidor)

sock = socket.socket( socket.AF_INET,
                     socket.SOCK_DGRAM)
sock.bind((IP_SERVER, PORT_SERVER))
print(f"Servidor UDP iniciado en {IP_SERVER}:{PORT_SERVER}")
print("Esperando datagramas...")

while True: 
    data, addr = sock.recvfrom(2048)
    print(f"Datagrama recibido de {addr} en {time.ctime()}:")
    print(data.decode())
    sock.sendto(data, addr)
