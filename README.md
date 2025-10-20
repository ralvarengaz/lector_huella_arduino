# 🔐 Sistema de Control de Asistencia por Huella Digital

**Versión:** 3.0  
**Fecha:** 2025-10-18  
**Autor:** ralvarengazGenera  
**Licencia:** MIT

---

## 📋 Descripción del Proyecto

Sistema completo y funcional de control de asistencia mediante sensor biométrico de huella digital DY50, Arduino UNO y una interfaz gráfica desarrollada en Python con Tkinter.

### ✨ Características Principales

- ✅ **Enrolamiento de huellas** con guía paso a paso
- ✅ **Verificación rápida** de identidad (< 1 segundo)
- ✅ **Registro automático** de asistencias con timestamp
- ✅ **Base de datos local** en CSV y Excel
- ✅ **Interfaz gráfica intuitiva** en español
- ✅ **Gestión completa de usuarios** registrados
- ✅ **Exportación de datos** en múltiples formatos
- ✅ **Feedback sonoro** con buzzer opcional
- ✅ **Capacidad de 255 huellas** máximo
- ✅ **Log en tiempo real** de comunicación serial

---

## 🛠️ Requisitos del Sistema

### Hardware Necesario

| Componente | Especificación | Cantidad |
|------------|----------------|----------|
| **Arduino UNO** | ATmega328P, 5V | 1 |
| **Sensor DY50** | Compatible R30x/ZFM | 1 |
| **Buzzer** | 5V pasivo/activo (opcional) | 1 |
| **Cables Dupont** | Macho-Macho | 4-5 |
| **Cable USB** | Tipo A a B (Arduino) | 1 |
| **PC** | Windows/Linux/macOS | 1 |

### Software Necesario

#### En PC:
- **Python**: 3.8 o superior
- **Librerías Python**:
  ```bash
  pip install pyserial pandas openpyxl
  ```

#### En Arduino:
- **Arduino IDE**: 1.8.x o 2.x
- **Librería**: Adafruit Fingerprint Sensor Library

---

## 🔌 Diagrama de Conexiones

### Conexión Principal: Sensor DY50 ↔ Arduino UNO

```
┌─────────────────────┐         ┌──────────────────────┐
│   Sensor DY50       │         │    Arduino UNO       │
│                     │         │                      │
│  ┌────────────┐     │         │                      │
│  │  [Lector]  │     │         │                      │
│  │  Táctil    │     │         │                      │
│  └────────────┘     │         │                      │
│                     │         │                      │
│  Pin 1: VCC (NARANJA)  ├─────────┤ 3.3V                   │
│  Pin 2: GND (AMARILLO) ├─────────┤ GND                  │
│  Pin 3: TX  (NARANJA) ├─────────┤ D10 (RX Software)    │
│  Pin 4: RX  (VERDE)├─────────┤ D11 (TX Software)    │
│                     │         │                      │
└─────────────────────┘         │  D6 ──┬──►(+) Buzzer│
                                │       │              │
                                │      GND◄──(-) Buzzer│
                                └──────────────────────┘
```

### Tabla de Conexiones Detallada

| Sensor DY50 | Color Cable | Arduino UNO | Descripción |
|-------------|-------------|-------------|-------------|
| **VCC** (Pin 1) | 🔴 Rojo | **5V** | Alimentación positiva |
| **GND** (Pin 2) | ⚫ Negro | **GND** | Tierra/Ground |
| **TX** (Pin 3) | 🟢 Verde | **D10** | Transmisión de datos (Sensor → Arduino) |
| **RX** (Pin 4) | ⚪ Blanco | **D11** | Recepción de datos (Arduino → Sensor) |

### Conexión Opcional: Buzzer

| Buzzer | Arduino UNO |
|--------|-------------|
| **+** (Positivo) | **D6** |
| **-** (Negativo/GND) | **GND** |

---

## ⚠️ Notas Importantes de Conexión

### 🔧 Precauciones Eléctricas

1. **Alimentación del Sensor:**
   - El DY50 funciona con **3.3V a 5V**
   - Consumo típico: **50-100mA** en operación
   - ⚠️ **NO conectar a más de 5.5V** (daña el sensor)

2. **Niveles Lógicos:**
   - Algunos DY50 tienen RX tolerante solo a **3.3V**
   - Si el fabricante lo indica, usar **divisor resistivo**:
     ```
     Arduino D11 ───[1kΩ]───┬──→ Sensor RX
                            │
                          [2kΩ]
                            │
                           GND
     ```

3. **Si el Sensor NO Detecta:**
   - Probar **INVIRTIENDO TX/RX**:
     - TX sensor → D11 (en vez de D10)
     - RX sensor → D10 (en vez de D11)

---

## 📥 Instalación Paso a Paso

### Paso 1: Configurar el Hardware

1. **Desconectar** todo de la alimentación
2. Realizar conexiones según el diagrama
3. **Verificar polaridad** de VCC/GND
4. Conectar Arduino a la PC por USB

### Paso 2: Instalar Arduino IDE

1. Descargar desde: https://www.arduino.cc/en/software
2. Instalar para tu sistema operativo
3. Abrir Arduino IDE

### Paso 3: Instalar Librería del Sensor

**Método 1: Gestor de Librerías (Recomendado)**
```
1. Arduino IDE → Tools → Manage Libraries...
2. Buscar: "Adafruit Fingerprint Sensor"
3. Instalar versión 2.1.5 o superior
4. Cerrar y reabrir Arduino IDE
```

**Método 2: Manual**
```bash
git clone https://github.com/adafruit/Adafruit-Fingerprint-Sensor-Library.git
# Copiar carpeta a: Documents/Arduino/libraries/
```

### Paso 4: Cargar Firmware al Arduino

1. Abrir `asistencia_huella_optimizado.ino` en Arduino IDE
2. Seleccionar:
   - **Board:** Arduino UNO
   - **Port:** COMx (Windows) o /dev/ttyUSBx (Linux)
3. Click en **Verify** (✓) para compilar
4. Verificar que use **< 70% RAM**
5. Click en **Upload** (→) para cargar
6. Esperar mensaje: **"Done uploading"**

### Paso 5: Verificar Conexión

1. Abrir **Serial Monitor** (Ctrl+Shift+M)
2. Configurar baudrate: **115200**
3. Debe aparecer:
   ```
   STATUS,Sensor OK
   STATUS,Huellas:0
   STATUS,READY
   ```

4. **Si aparece:** `ERROR,Sensor no detectado`
   - Verificar conexiones físicas
   - Probar invirtiendo TX/RX
   - Ver sección de Solución de Problemas

### Paso 6: Instalar Python y Dependencias

**Windows:**
```bash
# Descargar Python desde: https://www.python.org/downloads/
# Durante instalación: marcar "Add Python to PATH"

# Abrir CMD o PowerShell:
python --version
pip install pyserial pandas openpyxl
```

**Linux/macOS:**
```bash
# Verificar Python
python3 --version

# Instalar dependencias
pip3 install pyserial pandas openpyxl

# Si hay error de permisos:
sudo pip3 install pyserial pandas openpyxl
```

### Paso 7: Ejecutar Interfaz Gráfica

```bash
# Navegar a la carpeta del proyecto
cd /ruta/al/proyecto

# Ejecutar
python asistencia_gui_v2.py

# En Linux/macOS:
python3 asistencia_gui_v2.py
```

---

## 🚀 Guía de Uso Rápido

### 1️⃣ Conectar al Sistema

```
1. Ejecutar: python asistencia_gui_v2.py
2. Seleccionar puerto COM (ej: COM3)
3. Click "🔌 Conectar"
4. Esperar mensaje: "🟢 Conectado"
```

### 2️⃣ Enrolar Primera Huella

```
1. Ir a pestaña "👤 Enrolar Huella"
2. Ingresar ID: 101
3. Ingresar Nombre: "Juan Pérez"
4. Click "✅ Iniciar Enrolamiento"
5. Seguir instrucciones en pantalla:
   - Colocar dedo
   - Retirar dedo
   - Colocar mismo dedo nuevamente
6. Esperar mensaje: "✅ ¡ÉXITO!"
```

### 3️⃣ Marcar Asistencia

```
1. Ir a pestaña "✅ Marcar Asistencia"
2. Click "👆 Marcar Asistencia Ahora"
3. Colocar dedo en sensor
4. Sistema muestra:
   - ID del usuario
   - Nombre
   - Nivel de confianza (confidence)
   - Hora de registro
```

### 4️⃣ Ver Usuarios Registrados

```
1. Ir a pestaña "👥 Usuarios Registrados"
2. Ver lista completa con ID y nombres
3. Doble click en usuario para ver:
   - Total de asistencias
   - Última asistencia registrada
```

### 5️⃣ Exportar Datos

```
# Exportar registros de asistencia:
1. Pestaña "📊 Registros"
2. Click "📥 Exportar CSV" o "📊 Exportar XLSX"

# Exportar lista de usuarios:
1. Pestaña "👥 Usuarios Registrados"
2. Click "📥 Exportar Lista"
```

---

## 📁 Estructura de Archivos

```
proyecto-asistencia/
│
├── asistencia_huella_optimizado.ino    # Firmware Arduino
├── asistencia_gui_v2.py                # Interfaz gráfica Python
├── README.md                           # Este archivo
├── MANUAL_USUARIO.md                   # Manual detallado
├── DIAGRAMAS.md                        # Diagramas técnicos
│
├── registros_asistencia.csv            # [Auto-generado] Registros
├── registros_asistencia.xlsx           # [Auto-generado] Registros Excel
├── usuarios.csv                        # [Auto-generado] Base usuarios
└── usuarios_export_YYYYMMDD_HHMMSS.csv # [Exportación manual]
```

### Formato de Archivos Generados

**usuarios.csv:**
```csv
id,nombre
101,Juan Pérez
102,María García
```

**registros_asistencia.csv:**
```csv
fecha_hora,accion,resultado,id,nombre,confidence,mensaje
2025-10-18 19:15:30,ENROLL,OK,101,Juan Pérez,,Huella enrolada exitosamente
2025-10-18 19:30:45,MARCAR,OK,101,Juan Pérez,127,Asistencia marcada
```

---

## 🔧 Solución de Problemas

### ❌ Error: "Sensor no detectado"

**Síntomas:** 
- Serial Monitor muestra: `ERROR,Sensor no detectado`

**Soluciones:**
1. Verificar conexiones físicas (VCC, GND, TX, RX)
2. Confirmar alimentación 5V con multímetro
3. Probar invirtiendo TX/RX
4. Cambiar baudrate en línea 19 del .ino: `57600` → `9600`
5. Probar con otro sensor DY50

### ❌ Error: "Timeout esperando dedo"

**Síntomas:**
- Enrolamiento falla con código 255

**Soluciones:**
1. Presionar **más firme** el dedo sobre el sensor
2. Limpiar superficie del sensor con paño suave
3. Usar dedo **seco** (no húmedo)
4. Verificar que LED del sensor **encienda** al tocar
5. Enviar comando `TEST` desde Serial Monitor

### ❌ Error: "No hay suficiente memoria"

**Síntomas:**
- Compilación falla: `data section exceeds available space`

**Soluciones:**
1. Usar `asistencia_huella_optimizado.ino` (versión 3.0)
2. Verificar que RAM use < 70%
3. Si persiste, editar línea 19: `char cmdBuffer[32]` → `[24]`

### ❌ Error: "Puerto COM ocupado"

**Síntomas:**
- No se puede conectar desde la GUI

**Soluciones:**
1. Cerrar **Serial Monitor** del Arduino IDE
2. Cerrar otras aplicaciones que usen el puerto
3. Desconectar/reconectar USB
4. Reiniciar PC si persiste

### ❌ Error: "ModuleNotFoundError: pyserial"

**Síntomas:**
- Error al ejecutar GUI Python

**Soluciones:**
```bash
pip install pyserial pandas openpyxl

# Si persiste:
python -m pip install --upgrade pip
pip install --force-reinstall pyserial
```

### 🔍 Comando de Diagnóstico

Desde Serial Monitor del Arduino IDE:
```
TEST
```

Respuesta esperada:
```
STATUS,Test 15 seg
STATUS,Coloque dedo
[colocar dedo]
STATUS,Dedo detectado OK
```

---

## 📊 Especificaciones Técnicas

### Capacidades del Sistema

| Característica | Valor |
|----------------|-------|
| Máximo de huellas | 255 |
| Tiempo de enrolamiento | 10-15 segundos |
| Tiempo de verificación | < 1 segundo |
| Tasa de falsos rechazos (FRR) | < 1% |
| Tasa de falsa aceptación (FAR) | < 0.001% |
| Resolución del sensor | 500 DPI |
| Área de captura | 14mm x 18mm |
| Baudrate PC↔Arduino | 115200 bps |
| Baudrate Arduino↔Sensor | 57600 bps (auto-detect) |

### Consumo Eléctrico

| Componente | Consumo |
|------------|---------|
| Arduino UNO | 50mA @ 5V |
| Sensor DY50 (idle) | 10mA @ 5V |
| Sensor DY50 (activo) | 100mA @ 5V |
| Buzzer (opcional) | 20mA @ 5V |
| **Total máximo** | **170mA @ 5V** |

---

## 🔐 Seguridad y Privacidad

### Almacenamiento de Datos

- ✅ **Huellas almacenadas:** Solo en el sensor DY50 (hardware)
- ✅ **No se guardan imágenes:** Solo templates matemáticos
- ✅ **Datos personales:** Solo ID y nombre en CSV local
- ✅ **Sin conexión a internet:** Sistema totalmente offline

### Recomendaciones

1. **Backup regular** de archivos CSV
2. **Proteger físicamente** el Arduino y sensor
3. **No compartir** usuarios.csv públicamente
4. **Documentar** IDs asignados a cada persona

---

## 📈 Escalabilidad

### Limitaciones Actuales

- **255 usuarios máximo** (limitación del sensor DY50)
- **Almacenamiento local** (no multi-sede)
- **Un sensor a la vez** (no red de sensores)

### Posibles Mejoras Futuras

- 🔄 Sincronización con base de datos remota (MySQL/PostgreSQL)
- 🌐 API REST para múltiples puntos de control
- 📱 App móvil complementaria
- 🖼️ Captura de foto al marcar asistencia
- 📧 Notificaciones por email/WhatsApp
- 📊 Dashboard web de análisis

---

## 🤝 Contribuciones

Este es un proyecto de código abierto. Contribuciones bienvenidas:

1. Fork el repositorio
2. Crear rama: `git checkout -b feature/nueva-funcionalidad`
3. Commit: `git commit -am 'Agregar funcionalidad X'`
4. Push: `git push origin feature/nueva-funcionalidad`
5. Crear Pull Request

---

## 📄 Licencia

MIT License

Copyright (c) 2025 ralvarengazGenera

Se concede permiso gratuito a cualquier persona que obtenga una copia
de este software para usar, copiar, modificar, fusionar, publicar,
distribuir y/o vender copias del Software.

---

## 📞 Soporte y Contacto

- **Documentación completa:** Ver `MANUAL_USUARIO.md`
- **Diagramas técnicos:** Ver `DIAGRAMAS.md`
- **Issues:** Reportar problemas en GitHub Issues
- **Usuario:** ralvarengazGenera

---

## 🎓 Créditos y Referencias

- **Librería Adafruit Fingerprint:** https://github.com/adafruit/Adafruit-Fingerprint-Sensor-Library
- **Python Serial:** https://pythonhosted.org/pyserial/
- **Tkinter:** Documentación oficial de Python
- **Datasheet DY50:** Compatible con protocolo ZFM/R30x

---

## 📝 Historial de Versiones

### v3.0 - 2025-10-18
- ✅ Optimización de RAM para Arduino UNO (< 70%)
- ✅ Pestaña de Usuarios Registrados
- ✅ Auto-detección de baudrate del sensor
- ✅ Comando TEST para diagnóstico
- ✅ Timeout aumentado a 20 segundos
- ✅ Mensajes en PROGMEM (Flash)

### v2.0 - 2025-10-18
- ✅ Interfaz gráfica completa con Tkinter
- ✅ Exportación CSV/XLSX
- ✅ Log en tiempo real
- ✅ Múltiples pestañas

### v1.0 - 2025-10-18
- ✅ Versión inicial funcional
- ✅ Enrolamiento y verificación básica

---

## ✅ Checklist de Instalación

```
☐ Hardware conectado según diagrama
☐ Arduino IDE instalado
☐ Librería Adafruit Fingerprint instalada
☐ Firmware cargado en Arduino
☐ Sensor detectado (Serial Monitor)
☐ Python 3.8+ instalado
☐ Dependencias Python instaladas (pyserial, pandas, openpyxl)
☐ GUI ejecutándose sin errores
☐ Conexión exitosa desde GUI
☐ Primera huella enrolada correctamente
☐ Verificación funcional
☐ Archivos CSV generándose
```

---

**🎉 ¡Sistema listo para producción!**

*Última actualización: 2025-10-18 19:36:30 UTC*