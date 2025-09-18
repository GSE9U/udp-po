#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CHAT UDP SIMPLE
===============

Chat simple entre Windows y Linux.
Copia este archivo y ejecuta: python chat.py

Autor: Tutorial Redes Multimedia P0
"""

import socket
import sys
import platform
import time
import json
from datetime import datetime

class ChatUDP:
    def __init__(self, puerto=5004):
        self.puerto = puerto
        self.sistema = platform.system()
        self.socket = None
    
    def obtener_ip_local(self):
        """Obtiene la IP local"""
        try:
            temp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            temp_sock.connect(("8.8.8.8", 80))
            ip = temp_sock.getsockname()[0]
            temp_sock.close()
            return ip
        except:
            return "127.0.0.1"
    
    def crear_socket(self):
        """Crea socket UDP"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            if self.sistema == "Windows":
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            elif self.sistema == "Linux":
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEPORT, 1)
            return sock
        except Exception as e:
            print(f"Error al crear socket: {e}")
            return None
    
    def iniciar_servidor(self):
        """Inicia el servidor de chat"""
        print("🖥️  INICIANDO SERVIDOR DE CHAT")
        print(f"Sistema: {self.sistema}")
        
        self.socket = self.crear_socket()
        if not self.socket:
            return
        
        try:
            self.socket.bind(("0.0.0.0", self.puerto))
            ip_local = self.obtener_ip_local()
            print(f"✅ Servidor iniciado en {ip_local}:{self.puerto}")
            print("📱 Comparte tu IP con tu compañero para chatear")
            print("⏹️  Presiona Ctrl+C para detener\n")
            
            while True:
                try:
                    data, addr = self.socket.recvfrom(4096)
                    mensaje = json.loads(data.decode('utf-8'))
                    
                    print(f"📨 {addr[0]}: {mensaje['contenido']}")
                    
                    # Enviar confirmación
                    respuesta = {
                        "tipo": "confirmacion",
                        "contenido": "Mensaje recibido",
                        "timestamp": datetime.now().isoformat()
                    }
                    self.socket.sendto(json.dumps(respuesta).encode('utf-8'), addr)
                    
                except KeyboardInterrupt:
                    print("\n👋 Servidor detenido")
                    break
                except Exception as e:
                    print(f"Error: {e}")
        
        except Exception as e:
            print(f"Error al iniciar servidor: {e}")
        finally:
            if self.socket:
                self.socket.close()
    
    def chatear(self, ip_servidor):
        """Conecta y chatea con un servidor"""
        print(f"💬 CONECTANDO A {ip_servidor}")
        
        self.socket = self.crear_socket()
        if not self.socket:
            return
        
        try:
            print("✅ Conectado. Escribe 'quit' para salir\n")
            
            while True:
                mensaje = input("Tú: ").strip()
                if mensaje.lower() == 'quit':
                    break
                
                if mensaje:
                    # Enviar mensaje
                    data = {
                        "tipo": "mensaje",
                        "contenido": mensaje,
                        "timestamp": datetime.now().isoformat(),
                        "sistema": self.sistema
                    }
                    
                    self.socket.sendto(json.dumps(data).encode('utf-8'), (ip_servidor, self.puerto))
                    
                    # Esperar confirmación
                    try:
                        self.socket.settimeout(3.0)
                        respuesta_data, addr = self.socket.recvfrom(4096)
                        print("✅ Mensaje enviado")
                    except socket.timeout:
                        print("⚠️  No se recibió confirmación")
                    except Exception as e:
                        print(f"Error: {e}")
        
        except Exception as e:
            print(f"Error al chatear: {e}")
        finally:
            if self.socket:
                self.socket.close()
            print("👋 Desconectado")

def main():
    print("💬 CHAT UDP SIMPLE")
    print("=" * 30)
    
    chat = ChatUDP()
    ip_local = chat.obtener_ip_local()
    
    print(f"Sistema: {chat.sistema}")
    print(f"IP local: {ip_local}")
    print(f"Puerto: {chat.puerto}")
    
    print("\nOpciones:")
    print("1. Iniciar servidor (esperar mensajes)")
    print("2. Conectar a servidor")
    print("3. Salir")
    
    while True:
        opcion = input("\nSelecciona (1-3): ").strip()
        
        if opcion == "1":
            chat.iniciar_servidor()
            break
        elif opcion == "2":
            ip_servidor = input("IP del servidor: ").strip()
            if ip_servidor:
                chat.chatear(ip_servidor)
            break
        elif opcion == "3":
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Programa interrumpido")
    except Exception as e:
        print(f"Error: {e}")
