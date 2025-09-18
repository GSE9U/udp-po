#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHAT UDP CROSS-PLATFORM (WINDOWS <-> LINUX)
===========================================

Chat simple entre Windows y Linux usando UDP.
Un archivo para ambos sistemas operativos.

Uso:
- Para ser servidor: python comunicacion_cross_platform.py
- Para chatear: Selecciona la opción correspondiente

Autor: Tutorial Redes Multimedia P0
"""

import socket
import sys
import platform
import time
import json
from datetime import datetime

class ComunicacionUDP:
    """
    Clase para manejar comunicación UDP cross-platform
    """
    
    def __init__(self, puerto=5004):
        """
        Constructor de la clase
        
        Args:
            puerto (int): Puerto para la comunicación UDP
        """
        self.puerto = puerto
        self.sistema_operativo = platform.system()
        self.socket = None
        self.running = False
        
        print(f"Sistema operativo detectado: {self.sistema_operativo}")
        print(f"Puerto configurado: {self.puerto}")
    
    def crear_socket(self):
        """
        Crea un socket UDP configurado para el sistema operativo actual
        
        Returns:
            socket: Socket UDP configurado
        """
        try:
            # Crear socket UDP
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            # Configuraciones específicas por sistema operativo
            if self.sistema_operativo == "Windows":
                # En Windows, configurar para reutilizar la dirección
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                print("Configuración específica para Windows aplicada")
            elif self.sistema_operativo == "Linux":
                # En Linux, configurar para reutilizar la dirección y puerto
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
                print("Configuración específica para Linux aplicada")
            else:
                # Para macOS y otros sistemas
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                print("Configuración genérica aplicada")
            
            return sock
            
        except Exception as e:
            print(f"Error al crear socket: {e}")
            return None
    
    def obtener_ip_local(self):
        """
        Obtiene la IP local de la máquina
        
        Returns:
            str: IP local o '127.0.0.1' si no se puede determinar
        """
        try:
            # Crear un socket temporal para obtener la IP local
            temp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            temp_sock.connect(("8.8.8.8", 80))  # Conectar a un servidor externo
            ip_local = temp_sock.getsockname()[0]
            temp_sock.close()
            return ip_local
        except:
            return "127.0.0.1"  # IP de localhost como fallback
    
    def iniciar_servidor(self, ip="0.0.0.0"):
        """
        Inicia el servidor UDP
        
        Args:
            ip (str): IP donde escuchar (0.0.0.0 para todas las interfaces)
        """
        print(f"\n=== INICIANDO SERVIDOR UDP ===")
        print(f"IP: {ip}")
        print(f"Puerto: {self.puerto}")
        print(f"Sistema: {self.sistema_operativo}")
        
        self.socket = self.crear_socket()
        if not self.socket:
            print("Error: No se pudo crear el socket")
            return
        
        try:
            # Vincular el socket a la dirección y puerto
            self.socket.bind((ip, self.puerto))
            print(f"Servidor iniciado exitosamente en {ip}:{self.puerto}")
            print("Esperando conexiones...")
            print("Presiona Ctrl+C para detener el servidor\n")
            
            self.running = True
            
            while self.running:
                try:
                    # Recibir datos
                    data, addr = self.socket.recvfrom(4096)
                    
                    # Decodificar datos
                    try:
                        # Intentar decodificar como JSON
                        mensaje = json.loads(data.decode('utf-8'))
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] Datos JSON recibidos de {addr}:")
                        print(f"  Tipo: {mensaje.get('tipo', 'desconocido')}")
                        print(f"  Contenido: {mensaje.get('contenido', '')}")
                        print(f"  Timestamp: {mensaje.get('timestamp', '')}")
                    except json.JSONDecodeError:
                        # Si no es JSON, decodificar como texto plano
                        mensaje_texto = data.decode('utf-8')
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] Mensaje recibido de {addr}: {mensaje_texto}")
                    
                    # Enviar confirmación de recepción
                    respuesta = {
                        "tipo": "confirmacion",
                        "contenido": "Mensaje recibido correctamente",
                        "timestamp": datetime.now().isoformat(),
                        "servidor": self.sistema_operativo
                    }
                    
                    self.socket.sendto(json.dumps(respuesta).encode('utf-8'), addr)
                    print(f"Confirmación enviada a {addr}\n")
                    
                except KeyboardInterrupt:
                    print("\nServidor detenido por el usuario")
                    self.running = False
                    break
                except Exception as e:
                    print(f"Error en el servidor: {e}")
                    continue
        
        except Exception as e:
            print(f"Error al iniciar servidor: {e}")
        finally:
            if self.socket:
                self.socket.close()
                print("Socket cerrado")
    
    def enviar_mensaje(self, ip_destino, mensaje, tipo="texto"):
        """
        Envía un mensaje a una dirección IP específica
        
        Args:
            ip_destino (str): IP de destino
            mensaje (str): Mensaje a enviar
            tipo (str): Tipo de mensaje
        """
        print(f"\n=== ENVIANDO MENSAJE ===")
        print(f"Destino: {ip_destino}:{self.puerto}")
        print(f"Mensaje: {mensaje}")
        print(f"Tipo: {tipo}")
        
        self.socket = self.crear_socket()
        if not self.socket:
            print("Error: No se pudo crear el socket")
            return
        
        try:
            # Crear mensaje estructurado
            mensaje_estructurado = {
                "tipo": tipo,
                "contenido": mensaje,
                "timestamp": datetime.now().isoformat(),
                "sistema_origen": self.sistema_operativo
            }
            
            # Convertir a JSON y enviar
            data = json.dumps(mensaje_estructurado).encode('utf-8')
            self.socket.sendto(data, (ip_destino, self.puerto))
            print("Mensaje enviado exitosamente")
            
            # Esperar respuesta
            self.socket.settimeout(5.0)  # Timeout de 5 segundos
            try:
                respuesta_data, addr = self.socket.recvfrom(4096)
                respuesta = json.loads(respuesta_data.decode('utf-8'))
                print(f"Respuesta recibida de {addr}:")
                print(f"  Tipo: {respuesta.get('tipo', 'desconocido')}")
                print(f"  Contenido: {respuesta.get('contenido', '')}")
                print(f"  Servidor: {respuesta.get('servidor', 'desconocido')}")
            except socket.timeout:
                print("No se recibió respuesta (timeout)")
            except Exception as e:
                print(f"Error al recibir respuesta: {e}")
        
        except Exception as e:
            print(f"Error al enviar mensaje: {e}")
        finally:
            if self.socket:
                self.socket.close()

def mostrar_menu():
    """
    Muestra el menú principal de la aplicación
    """
    print("\n" + "=" * 50)
    print("💬 CHAT UDP CROSS-PLATFORM")
    print("=" * 50)
    print("1. 🖥️  Iniciar servidor (esperar mensajes)")
    print("2. 💬 Chatear con servidor")
    print("3. ℹ️  Información del sistema")
    print("4. 🚪 Salir")
    print("=" * 50)

def modo_interactivo(ip_destino):
    """
    Modo interactivo para chatear
    """
    print(f"\n💬 CHATEANDO CON {ip_destino}")
    print("Escribe 'quit' para salir del chat")
    print("-" * 50)
    
    comunicacion = ComunicacionUDP()
    
    while True:
        mensaje = input("Tú: ").strip()
        if mensaje.lower() == 'quit':
            print("👋 Saliendo del chat...")
            break
        
        if mensaje:
            print(f"📤 Enviando: {mensaje}")
            comunicacion.enviar_mensaje(ip_destino, mensaje)
            print("✅ Mensaje enviado")

def mostrar_info_sistema():
    """
    Muestra información del sistema para el chat
    """
    print("\n" + "=" * 50)
    print("ℹ️  INFORMACIÓN DEL SISTEMA")
    print("=" * 50)
    print(f"🖥️  Sistema: {platform.system()}")
    print(f"🐍 Python: {sys.version.split()[0]}")
    
    # Obtener IP local
    comunicacion = ComunicacionUDP()
    ip_local = comunicacion.obtener_ip_local()
    print(f"🌐 IP local: {ip_local}")
    print(f"🔌 Puerto: {comunicacion.puerto}")
    
    print(f"\n📋 Para chatear:")
    print(f"1. Comparte tu IP: {ip_local}")
    print(f"2. El otro usuario usa esta IP para conectarse")
    print(f"3. Ambos usan el puerto: {comunicacion.puerto}")

def main():
    """
    Función principal de la aplicación
    """
    print("💬 ¡Bienvenido al Chat UDP Cross-Platform!")
    print("Comunícate entre Windows y Linux fácilmente")
    
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-4): ").strip()
        
        if opcion == "1":
            # Iniciar servidor
            print("\n🖥️  INICIANDO SERVIDOR")
            print("El servidor esperará mensajes de otros usuarios")
            ip = input("IP para escuchar (Enter para todas las interfaces): ").strip()
            if not ip:
                ip = "0.0.0.0"
            
            comunicacion = ComunicacionUDP()
            comunicacion.iniciar_servidor(ip)
        
        elif opcion == "2":
            # Chatear con servidor
            print("\n💬 CHATEAR CON SERVIDOR")
            ip_destino = input("IP del servidor: ").strip()
            if not ip_destino:
                print("❌ Error: Debes especificar la IP del servidor")
                continue
            
            print(f"Conectando a {ip_destino}...")
            modo_interactivo(ip_destino)
        
        elif opcion == "3":
            # Información del sistema
            mostrar_info_sistema()
        
        elif opcion == "4":
            # Salir
            print("👋 ¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida. Por favor, selecciona una opción del 1 al 4.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario")
    except Exception as e:
        print(f"\nError inesperado: {e}")
        sys.exit(1)
