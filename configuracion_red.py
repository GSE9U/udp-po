#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONFIGURACIÓN DE RED PARA COMUNICACIÓN WINDOWS <-> LINUX
========================================================

Este archivo contiene configuraciones específicas para la comunicación
entre sistemas Windows y Linux, incluyendo:

- Detección de IPs de red
- Configuración de firewall
- Pruebas de conectividad
- Configuración de puertos

Autor: Tutorial Redes Multimedia P0
Fecha: 2024
"""

import socket
import subprocess
import platform
import json
import time
from datetime import datetime

class ConfiguradorRed:
    """
    Clase para configurar la comunicación de red entre Windows y Linux
    """
    
    def __init__(self):
        """Constructor de la clase"""
        self.sistema_operativo = platform.system()
        self.ip_local = self.obtener_ip_local()
        self.puerto_default = 5004
        
    def obtener_ip_local(self):
        """
        Obtiene la IP local de la máquina
        
        Returns:
            str: IP local
        """
        try:
            # Método 1: Conectar a un servidor externo
            temp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            temp_sock.connect(("8.8.8.8", 80))
            ip = temp_sock.getsockname()[0]
            temp_sock.close()
            return ip
        except:
            try:
                # Método 2: Usar hostname
                hostname = socket.gethostname()
                ip = socket.gethostbyname(hostname)
                return ip
            except:
                return "127.0.0.1"
    
    def obtener_ips_red(self):
        """
        Obtiene todas las IPs de red disponibles
        
        Returns:
            list: Lista de IPs de red
        """
        ips = []
        
        try:
            if self.sistema_operativo == "Windows":
                # Comando para Windows
                result = subprocess.run(['ipconfig'], capture_output=True, text=True)
                lines = result.stdout.split('\n')
                
                for line in lines:
                    if 'IPv4' in line and '192.168.' in line:
                        ip = line.split(':')[-1].strip()
                        if ip and ip != '127.0.0.1':
                            ips.append(ip)
                    elif 'IPv4' in line and '10.' in line:
                        ip = line.split(':')[-1].strip()
                        if ip and ip != '127.0.0.1':
                            ips.append(ip)
            
            elif self.sistema_operativo == "Linux":
                # Comando para Linux
                result = subprocess.run(['hostname', '-I'], capture_output=True, text=True)
                if result.returncode == 0:
                    ips = result.stdout.strip().split()
                    ips = [ip for ip in ips if ip != '127.0.0.1']
            
        except Exception as e:
            print(f"Error al obtener IPs de red: {e}")
        
        return ips
    
    def verificar_puerto_disponible(self, puerto):
        """
        Verifica si un puerto está disponible
        
        Args:
            puerto (int): Puerto a verificar
        
        Returns:
            bool: True si está disponible, False si no
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', puerto))
            sock.close()
            return result != 0
        except:
            return False
    
    def encontrar_puerto_disponible(self, puerto_inicial=5004):
        """
        Encuentra un puerto disponible empezando desde puerto_inicial
        
        Args:
            puerto_inicial (int): Puerto inicial para buscar
        
        Returns:
            int: Puerto disponible
        """
        puerto = puerto_inicial
        while puerto < puerto_inicial + 100:  # Buscar en un rango de 100 puertos
            if self.verificar_puerto_disponible(puerto):
                return puerto
            puerto += 1
        
        # Si no encuentra ninguno, usar un puerto aleatorio
        import random
        return random.randint(50000, 60000)
    
    def probar_conectividad(self, ip_destino, puerto, timeout=5):
        """
        Prueba la conectividad con una IP y puerto específicos
        
        Args:
            ip_destino (str): IP de destino
            puerto (int): Puerto de destino
            timeout (int): Timeout en segundos
        
        Returns:
            bool: True si hay conectividad, False si no
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(timeout)
            
            # Enviar un mensaje de prueba
            mensaje_prueba = {
                "tipo": "prueba_conectividad",
                "timestamp": datetime.now().isoformat(),
                "origen": self.ip_local
            }
            
            data = json.dumps(mensaje_prueba).encode('utf-8')
            sock.sendto(data, (ip_destino, puerto))
            
            # Intentar recibir respuesta
            try:
                respuesta, addr = sock.recvfrom(1024)
                sock.close()
                return True
            except socket.timeout:
                sock.close()
                return False
                
        except Exception as e:
            print(f"Error en prueba de conectividad: {e}")
            return False
    
    def configurar_firewall_windows(self, puerto):
        """
        Configura el firewall de Windows para permitir el puerto
        
        Args:
            puerto (int): Puerto a configurar
        
        Returns:
            bool: True si se configuró correctamente
        """
        if self.sistema_operativo != "Windows":
            return True
        
        try:
            # Comando para agregar regla de firewall
            comando = f'netsh advfirewall firewall add rule name="UDP_Port_{puerto}" dir=in action=allow protocol=UDP localport={puerto}'
            
            result = subprocess.run(comando, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"Regla de firewall agregada para puerto {puerto}")
                return True
            else:
                print(f"Error al configurar firewall: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"Error al configurar firewall: {e}")
            return False
    
    def configurar_firewall_linux(self, puerto):
        """
        Configura el firewall de Linux para permitir el puerto
        
        Args:
            puerto (int): Puerto a configurar
        
        Returns:
            bool: True si se configuró correctamente
        """
        if self.sistema_operativo != "Linux":
            return True
        
        try:
            # Comando para ufw (Ubuntu/Debian)
            comando_ufw = f'ufw allow {puerto}/udp'
            result = subprocess.run(comando_ufw, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"Regla de firewall agregada para puerto {puerto}")
                return True
            else:
                # Intentar con iptables
                comando_iptables = f'iptables -A INPUT -p udp --dport {puerto} -j ACCEPT'
                result = subprocess.run(comando_iptables, shell=True, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print(f"Regla de iptables agregada para puerto {puerto}")
                    return True
                else:
                    print(f"Error al configurar firewall: {result.stderr}")
                    return False
                    
        except Exception as e:
            print(f"Error al configurar firewall: {e}")
            return False
    
    def generar_configuracion(self):
        """
        Genera un archivo de configuración con la información de red
        
        Returns:
            dict: Configuración generada
        """
        puerto = self.encontrar_puerto_disponible()
        ips_red = self.obtener_ips_red()
        
        configuracion = {
            "sistema_operativo": self.sistema_operativo,
            "ip_local": self.ip_local,
            "ips_red": ips_red,
            "puerto": puerto,
            "timestamp": datetime.now().isoformat(),
            "configuracion_firewall": {
                "windows": self.configurar_firewall_windows(puerto),
                "linux": self.configurar_firewall_linux(puerto)
            }
        }
        
        return configuracion
    
    def guardar_configuracion(self, archivo="config_red.json"):
        """
        Guarda la configuración en un archivo JSON
        
        Args:
            archivo (str): Nombre del archivo de configuración
        """
        configuracion = self.generar_configuracion()
        
        try:
            with open(archivo, 'w', encoding='utf-8') as f:
                json.dump(configuracion, f, indent=2, ensure_ascii=False)
            
            print(f"Configuración guardada en {archivo}")
            return True
        except Exception as e:
            print(f"Error al guardar configuración: {e}")
            return False
    
    def cargar_configuracion(self, archivo="config_red.json"):
        """
        Carga la configuración desde un archivo JSON
        
        Args:
            archivo (str): Nombre del archivo de configuración
        
        Returns:
            dict: Configuración cargada o None si hay error
        """
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                configuracion = json.load(f)
            
            print(f"Configuración cargada desde {archivo}")
            return configuracion
        except Exception as e:
            print(f"Error al cargar configuración: {e}")
            return None
    
    def mostrar_informacion_red(self):
        """
        Muestra información detallada de la red
        """
        print("\n" + "=" * 60)
        print("INFORMACIÓN DE RED")
        print("=" * 60)
        
        print(f"Sistema operativo: {self.sistema_operativo}")
        print(f"IP local: {self.ip_local}")
        
        ips_red = self.obtener_ips_red()
        if ips_red:
            print(f"IPs de red disponibles:")
            for i, ip in enumerate(ips_red, 1):
                print(f"  {i}. {ip}")
        else:
            print("No se encontraron IPs de red adicionales")
        
        puerto = self.encontrar_puerto_disponible()
        print(f"Puerto recomendado: {puerto}")
        
        print(f"\nPara conectarse desde otra máquina:")
        print(f"  IP: {self.ip_local}")
        print(f"  Puerto: {puerto}")
        
        print(f"\nComandos de prueba:")
        print(f"  Windows: python comunicacion_cross_platform.py")
        print(f"  Linux: python3 comunicacion_cross_platform.py")

def main():
    """
    Función principal para configurar la red
    """
    print("CONFIGURADOR DE RED PARA COMUNICACIÓN WINDOWS <-> LINUX")
    print("=" * 60)
    
    configurador = ConfiguradorRed()
    
    while True:
        print("\nOpciones disponibles:")
        print("1. Mostrar información de red")
        print("2. Generar configuración")
        print("3. Probar conectividad")
        print("4. Configurar firewall")
        print("5. Salir")
        
        opcion = input("\nSelecciona una opción (1-5): ").strip()
        
        if opcion == "1":
            configurador.mostrar_informacion_red()
        
        elif opcion == "2":
            configuracion = configurador.generar_configuracion()
            print("\nConfiguración generada:")
            print(json.dumps(configuracion, indent=2, ensure_ascii=False))
            
            guardar = input("\n¿Guardar en archivo? (s/n): ").strip().lower()
            if guardar == 's':
                configurador.guardar_configuracion()
        
        elif opcion == "3":
            ip_destino = input("IP de destino para probar: ").strip()
            if ip_destino:
                puerto = int(input("Puerto (Enter para 5004): ").strip() or "5004")
                print(f"\nProbando conectividad con {ip_destino}:{puerto}...")
                
                if configurador.probar_conectividad(ip_destino, puerto):
                    print("✓ Conectividad exitosa")
                else:
                    print("✗ No se pudo establecer conexión")
        
        elif opcion == "4":
            puerto = int(input("Puerto a configurar en firewall: ").strip() or "5004")
            print(f"\nConfigurando firewall para puerto {puerto}...")
            
            if configurador.sistema_operativo == "Windows":
                configurador.configurar_firewall_windows(puerto)
            elif configurador.sistema_operativo == "Linux":
                configurador.configurar_firewall_linux(puerto)
            else:
                print("Configuración de firewall no disponible para este sistema")
        
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        
        else:
            print("Opción inválida. Por favor, selecciona una opción del 1 al 5.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario")
    except Exception as e:
        print(f"\nError inesperado: {e}")
