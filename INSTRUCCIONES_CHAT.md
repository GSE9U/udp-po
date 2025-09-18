# 💬 Instrucciones para Chatear

## 🚀 Pasos Simples

### Paso 1: Obtener tu IP
```bash
python comunicacion_cross_platform.py
# Selecciona opción 3: Información del sistema
# Anota tu IP local (ejemplo: 192.168.1.100)
```

### Paso 2: Decidir quién es servidor
- **Servidor**: La persona que espera recibir mensajes
- **Cliente**: La persona que se conecta al servidor

### Paso 3: Iniciar el servidor
```bash
python comunicacion_cross_platform.py
# Selecciona opción 1: Iniciar servidor
# Presiona Enter para usar todas las interfaces
```

### Paso 4: Conectarse al servidor
```bash
python comunicacion_cross_platform.py
# Selecciona opción 2: Chatear con servidor
# Ingresa la IP del servidor (ejemplo: 192.168.1.100)
```

### Paso 5: ¡Chatear!
- Escribe tu mensaje y presiona Enter
- Escribe 'quit' para salir

## 🔧 Solución de Problemas

### No puedo conectarme
1. Verifica que ambos estén en la misma red WiFi
2. Verifica que la IP sea correcta
3. Prueba con la IP 127.0.0.1 si están en la misma computadora

### Puerto ocupado
- El programa automáticamente encuentra un puerto libre
- Si hay problemas, reinicia el programa

### Firewall bloquea
- En Windows: Permite el programa en el firewall
- En Linux: Ejecuta `python configuracion_red.py` para configurar automáticamente

## 📱 Ejemplo de Uso

**Usuario A (Servidor):**
```
💬 ¡Bienvenido al Chat UDP Cross-Platform!
Comunícate entre Windows y Linux fácilmente

==================================================
💬 CHAT UDP CROSS-PLATFORM
==================================================
1. 🖥️  Iniciar servidor (esperar mensajes)
2. 💬 Chatear con servidor
3. ℹ️  Información del sistema
4. 🚪 Salir
==================================================

Selecciona una opción (1-4): 1

🖥️  INICIANDO SERVIDOR
El servidor esperará mensajes de otros usuarios
IP para escuchar (Enter para todas las interfaces): [Enter]

Servidor UDP iniciado en 0.0.0.0:5004
Esperando mensajes...
```

**Usuario B (Cliente):**
```
💬 ¡Bienvenido al Chat UDP Cross-Platform!
Comunícate entre Windows y Linux fácilmente

==================================================
💬 CHAT UDP CROSS-PLATFORM
==================================================
1. 🖥️  Iniciar servidor (esperar mensajes)
2. 💬 Chatear con servidor
3. ℹ️  Información del sistema
4. 🚪 Salir
==================================================

Selecciona una opción (1-4): 2

💬 CHATEAR CON SERVIDOR
IP del servidor: 192.168.1.100
Conectando a 192.168.1.100...

💬 CHATEANDO CON 192.168.1.100
Escribe 'quit' para salir del chat
--------------------------------------------------
Tú: Hola, ¿cómo estás?
📤 Enviando: Hola, ¿cómo estás?
✅ Mensaje enviado
Tú: quit
👋 Saliendo del chat...
```

## 🎯 ¡Listo!

Con estos pasos podrás chatear fácilmente entre Windows y Linux. ¡Disfruta tu chat!
