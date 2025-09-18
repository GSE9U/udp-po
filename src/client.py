import socket
import time

# Declaración de variables
IP_SERVER = "127.0.0.1"
PORT_SERVER = 5004

# Se crea un socket para enviar (cliente)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Cliente UDP iniciado")
print(f"Conectando al servidor en {IP_SERVER}:{PORT_SERVER}")

try:
    while True:
        # Solicitar mensaje al usuario
        message = input("Ingrese un mensaje (o 'quit' para salir): ")
        
        if message.lower() == 'quit':
            break
            
        # Enviar mensaje al servidor
        sock.sendto(message.encode(), (IP_SERVER, PORT_SERVER))
        print(f"Mensaje enviado: {message}")
        
        # Recibir respuesta del servidor
        data, addr = sock.recvfrom(2048)
        print(f"Respuesta recibida de {addr}: {data.decode()}")
        print("-" * 50)
        
except KeyboardInterrupt:
    print("\nCliente cerrado por el usuario")
except Exception as e:
    print(f"Error: {e}")
finally:
    sock.close()
    print("Socket cerrado")
