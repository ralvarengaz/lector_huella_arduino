# 📖 Manual de Usuario - Sistema de Control de Asistencia

**Versión:** 3.0  
**Fecha:** 2025-10-18  
**Nivel:** Usuario Final

---

## 🎯 Objetivo del Manual

Este manual está diseñado para **usuarios finales** sin conocimientos técnicos. Aprenderá a usar el sistema de asistencia por huella digital de forma sencilla.

---

## 📚 Tabla de Contenidos

1. [Introducción](#introducción)
2. [Inicio Rápido](#inicio-rápido)
3. [Conectar al Sistema](#conectar-al-sistema)
4. [Registrar Nuevo Usuario](#registrar-nuevo-usuario)
5. [Marcar Asistencia](#marcar-asistencia)
6. [Ver Usuarios Registrados](#ver-usuarios-registrados)
7. [Consultar Registros](#consultar-registros)
8. [Administración](#administración)
9. [Exportar Datos](#exportar-datos)
10. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## 🎬 Introducción

### ¿Qué es este sistema?

Sistema automatizado que permite:
- ✅ **Registrar huellas digitales** de usuarios
- ✅ **Marcar asistencia** con solo tocar el sensor
- ✅ **Consultar historial** de entradas/salidas
- ✅ **Exportar reportes** en Excel

### ¿Qué necesito para usarlo?

- 🖥️ Computadora con el programa instalado
- 🔌 Dispositivo Arduino conectado por USB
- 👆 Sensor de huella conectado

---

## ⚡ Inicio Rápido

### Encender el Sistema

1. **Conectar** el dispositivo Arduino al puerto USB de la computadora
2. Esperar a que Windows/Mac reconozca el dispositivo (luz LED parpadea)
3. **Abrir** el programa haciendo doble clic en el ícono de la aplicación
4. Ver pantalla principal:

```
┌────────────────────────────────────────────────┐
│  🔐 Sistema de Control de Asistencia          │
├────────────────────────────────────────────────┤
│  📡 Conexión                                   │
│  Puerto COM: [COM3       ▼]  🔄  🔌 Conectar  │
│  Estado: ⚫ Desconectado                       │
└────────────────────────────────────────────────┘
```

---

## 🔌 Conectar al Sistema

### Paso a Paso

#### 1. Seleccionar Puerto

```
┌─────────────────────────────┐
│ Puerto COM: [COM3       ▼] │ ← Click aquí
├─────────────────────────────┤
│ COM1                        │
│ COM3  ← Arduino UNO         │ ← Seleccionar este
│ COM4                        │
└─────────────────────────────┘
```

**💡 Tip:** Si no aparece ningún puerto, click en **"🔄 Actualizar"**

#### 2. Conectar

1. Click en botón **"🔌 Conectar"**
2. Esperar 2-3 segundos
3. Estado cambia a: **"🟢 Conectado"**

```
✅ CONEXIÓN EXITOSA:
┌────────────────────────────────────┐
│ Estado: 🟢 Conectado               │
└────────────────────────────────────┘
```

#### 3. Verificación

En la pestaña **"📜 Log Serial"** debe aparecer:
```
[19:30:45] 📥 RX: STATUS,Sensor OK
[19:30:45] 📥 RX: STATUS,Huellas:0
[19:30:45] 📥 RX: STATUS,READY
```

### ⚠️ Problemas de Conexión

| Problema | Solución |
|----------|----------|
| No aparece puerto COM | Verificar cable USB conectado |
| Error al conectar | Cambiar a otro puerto COM |
| Se desconecta solo | Verificar cable USB (puede estar dañado) |

---

## 👤 Registrar Nuevo Usuario

### Proceso Completo de Enrolamiento

#### Paso 1: Ir a Pestaña "Enrolar Huella"

```
┌─────────────────────────────────────────┐
│ [👤 Enrolar Huella] ← CLICK AQUÍ       │
│  ✅ Marcar Asistencia                   │
│  👥 Usuarios Registrados                │
└─────────────────────────────────────────┘
```

#### Paso 2: Completar Formulario

```
┌────────────────────────────────────────────┐
│     📝 Registrar Nueva Huella              │
├────────────────────────────────────────────┤
│  ID Usuario (1-255):  [101    ]           │
│  Nombre Completo:     [Juan Pérez      ]  │
│                                            │
│         [✅ Iniciar Enrolamiento]          │
└────────────────────────────────────────────┘
```

**📋 Reglas para llenar:**

- **ID Usuario:** 
  - Número único del 1 al 255
  - Ejemplo: 101, 102, 103...
  - ⚠️ No repetir IDs ya usados

- **Nombre Completo:**
  - Nombre y apellidos de la persona
  - Ejemplo: "Juan Pérez", "María García López"
  - Sin caracteres especiales raros

#### Paso 3: Proceso de Captura (Automático)

Después de hacer click en **"✅ Iniciar Enrolamiento"**, seguir instrucciones:

##### 📍 **Captura 1:**
```
┌─────────────────────────────────────────┐
│ Estado:                                 │
├─────────────────────────────────────────┤
│ PASO 1: Coloque el dedo FIRMEMENTE     │
│         en el sensor                    │
│                                         │
│ Esperando hasta 20 segundos...          │
│                                         │
│     [Gráfico del sensor]                │
│          👆                             │
│     ╔═══════════════╗                   │
│     ║   COLOCAR     ║                   │
│     ║   DEDO AQUÍ   ║                   │
│     ╚═══════════════╝                   │
└─────────────────────────────────────────┘
```

**💡 Tips para buena captura:**
- Presionar **firme** pero sin exagerar
- Cubrir **toda el área** del sensor
- Dedo **seco** (no húmedo o sudado)
- Esperar que el **LED encienda**

##### 📍 **Retirar Dedo:**
```
┌─────────────────────────────────────────┐
│ Imagen capturada exitosamente!          │
│                                         │
│ PASO 2: RETIRE completamente el dedo   │
│                                         │
│     [Gráfico del sensor]                │
│          ✋ (retirar)                    │
│     ╔═══════════════╗                   │
│     ║               ║                   │
│     ║     VACÍO     ║                   │
│     ╚═══════════════╝                   │
└─────────────────────────────────────────┘
```

##### 📍 **Captura 2:**
```
┌─────────────────────────────────────────┐
│ Dedo retirado correctamente             │
│                                         │
│ PASO 3: Coloque el MISMO dedo           │
│         nuevamente                      │
│                                         │
│ Presione FIRME...                       │
│                                         │
│     [Gráfico del sensor]                │
│          👆                             │
│     ╔═══════════════╗                   │
│     ║   COLOCAR     ║                   │
│     ║   MISMO DEDO  ║                   │
│     ╚═══════════════╝                   │
└─────────────────────────────────────────┘
```

**⚠️ IMPORTANTE:** Usar el **MISMO dedo** en ambas capturas

#### Paso 4: Confirmación

Si todo salió bien:

```
┌─────────────────────────────────────────┐
│ ✅ ¡ÉXITO!                              │
│                                         │
│ Usuario 101 - Juan Pérez enrolado      │
│                                         │
│ La huella ha sido registrada            │
│ correctamente en el sistema.            │
└─────────────────────────────────────────┘
```

**🎉 ¡Huella registrada exitosamente!**

### 🎯 Mejores Prácticas para Enrolar

| ✅ Hacer | ❌ No Hacer |
|---------|------------|
| Limpiar dedo antes | Usar dedo húmedo o sudado |
| Presionar firme | Presionar muy suave |
| Cubrir todo el sensor | Colocar solo la punta |
| Usar mismo dedo 2 veces | Cambiar de dedo |
| Dedo perpendicular | Dedo inclinado |

---

## ✅ Marcar Asistencia

### Proceso Simple

#### Paso 1: Ir a Pestaña "Marcar Asistencia"

```
┌─────────────────────────────────────────┐
│  👤 Enrolar Huella                      │
│ [✅ Marcar Asistencia] ← CLICK AQUÍ    │
│  👥 Usuarios Registrados                │
└─────────────────────────────────────────┘
```

#### Paso 2: Iniciar Verificación

```
┌────────────────────────────────────────────┐
│    ✅ Verificar Huella y Marcar            │
├────────────────────────────────────────────┤
│                                            │
│  Coloque el dedo en el sensor cuando      │
│  presione el botón                         │
│                                            │
│      [👆 Marcar Asistencia Ahora]          │
│                                            │
└────────────────────────────────────────────┘
```

1. Click en **"👆 Marcar Asistencia Ahora"**
2. **Colocar dedo** en el sensor

#### Paso 3: Resultado

Si la huella se reconoce:

```
┌────────────────────────────────────────────┐
│ Resultado:                                 │
├────────────────────────────────────────────┤
│ ✅ HUELLA VERIFICADA                       │
│                                            │
│ ID: 101                                    │
│ Nombre: Juan Pérez                         │
│ Confidence: 127                            │
│ Hora: 19:30:45                             │
│                                            │
│ [Se ha registrado la asistencia]           │
└────────────────────────────────────────────┘
```

**🔔 Además:**
- Buzzer emite pitido de confirmación
- Se guarda registro automático en el sistema
- Aparece en la tabla de Registros

Si NO se reconoce:

```
┌────────────────────────────────────────────┐
│ ❌ VERIFICACIÓN FALLIDA                    │
│                                            │
│ No coincide con ninguna huella             │
│ registrada                                 │
│                                            │
│ Intente nuevamente o contacte al          │
│ administrador                              │
└────────────────────────────────────────────┘
```

### 📊 Nivel de Confianza (Confidence)

| Valor | Significado |
|-------|-------------|
| 100-200 | ✅ Excelente coincidencia |
| 50-99 | ⚠️ Coincidencia aceptable |
| < 50 | ❌ Coincidencia dudosa (rechazada) |

---

## 👥 Ver Usuarios Registrados

### Acceder a la Lista

#### Paso 1: Ir a Pestaña

```
┌─────────────────────────────────────────┐
│  👤 Enrolar Huella                      │
│  ✅ Marcar Asistencia                   │
│ [👥 Usuarios Registrados] ← CLICK AQUÍ │
└─────────────────────────────────────────┘
```

#### Paso 2: Ver Tabla

```
┌────────────────────────────────────────────────────────────┐
│  👥 Lista de Usuarios Registrados       Total: 3 usuarios  │
├─────┬──────────────────────┬──────────────────────────────┤
│ ID  │ Nombre Completo      │ Fecha de Registro            │
├─────┼──────────────────────┼──────────────────────────────┤
│ 101 │ Juan Pérez           │ 2025-10-18 19:15:30          │
│ 102 │ María García         │ 2025-10-18 19:20:45          │
│ 103 │ Carlos López Torres  │ 2025-10-18 19:25:12          │
└─────┴──────────────────────┴──────────────────────────────┘
```

### Ver Detalles de un Usuario

#### Doble Click en Cualquier Usuario:

```
┌────────────────────────────────────────┐
│   👤 Detalles del Usuario              │
├────────────────────────────────────────┤
│                                        │
│  ID:                101                │
│  Nombre:            Juan Pérez         │
│  Registrado:        2025-10-18 19:15   │
│  Asistencias:       15                 │
│  Última asistencia: 2025-10-18 19:30   │
│                                        │
│            [Cerrar]                    │
└────────────────────────────────────────┘
```

**📊 Información mostrada:**
- Número de veces que ha marcado asistencia
- Fecha/hora de la última vez que marcó

### Botones Disponibles

```
[🔄 Recargar]     - Actualiza la tabla con datos recientes
[📥 Exportar Lista] - Guarda lista en Excel
```

---

## 📊 Consultar Registros

### Ver Historial Completo

#### Paso 1: Ir a Pestaña "Registros"

```
┌─────────────────────────────────────────┐
│  ⚙️ Administrar                         │
│ [📊 Registros] ← CLICK AQUÍ            │
│  📜 Log Serial                          │
└─────────────────────────────────────────┘
```

#### Paso 2: Ver Tabla de Registros

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Fecha/Hora          │Acción │Resultado│ID │Nombre     │Confidence│Mensaje       │
├─────────────────────┼───────┼─────────┼───┼───────────┼──────────┼──────────────┤
│ 2025-10-18 19:30:45 │MARCAR │OK       │101│Juan Pérez │127       │Asist. marcada│
│ 2025-10-18 19:28:12 │MARCAR │OK       │102│María G.   │115       │Asist. marcada│
│ 2025-10-18 19:25:12 │ENROLL │OK       │103│Carlos L.  │          │Enrolado      │
│ 2025-10-18 19:20:45 │ENROLL │OK       │102│María G.   │          │Enrolado      │
│ 2025-10-18 19:15:30 │ENROLL │OK       │101│Juan Pérez │          │Enrolado      │
└─────────────────────┴───────┴─────────┴───┴───────────┴──────────┴──────────────┘
```

### Tipos de Acciones Registradas

| Acción | Descripción |
|--------|-------------|
| **ENROLL** | Registro de nueva huella |
| **MARCAR** | Asistencia marcada |
| **DELETE** | Huella eliminada |
| **CLEAR** | Base de datos borrada |

### Botones de Exportación

```
[📥 Exportar CSV]  - Guarda en formato texto (Excel puede abrirlo)
[📊 Exportar XLSX] - Guarda directo en formato Excel
[🔄 Recargar]      - Actualiza tabla con datos recientes
```

---

## ⚙️ Administración

### Eliminar Usuario

⚠️ **PRECAUCIÓN:** Esta acción elimina permanentemente la huella del sensor

#### Paso 1: Ir a Pestaña "Administrar"

```
┌─────────────────────────────────────────┐
│  👥 Usuarios Registrados                │
│ [⚙️ Administrar] ← CLICK AQUÍ          │
│  📊 Registros                           │
└─────────────────────────────────────────┘
```

#### Paso 2: Ingresar ID a Eliminar

```
┌────────────────────────────────────────┐
│  Eliminar huella por ID:               │
├────────────────────────────────────────┤
│  ID Usuario: [102    ]                 │
│                                        │
│    [🗑️ Eliminar Huella]                │
└────────────────────────────────────────┘
```

#### Paso 3: Confirmar

```
┌────────────────────────────────────────┐
│           Confirmar                    │
├────────────────────────────────────────┤
│ ¿Eliminar huella ID 102?               │
│                                        │
│    [Sí]              [No]              │
└────────────────────────────────────────┘
```

**✅ Si confirma:** Huella eliminada del sensor y lista de usuarios

### Borrar TODA la Base de Datos

⚠️ **PELIGRO EXTREMO:** Elimina TODAS las huellas registradas

#### Paso 1: Click en Botón Rojo

```
┌────────────────────────────────────────┐
│    ⚠️ Zona Peligrosa                   │
├────────────────────────────────────────┤
│                                        │
│  [💣 Borrar TODA la Base de Datos]     │
│                                        │
│  (Esta acción no se puede deshacer)    │
└────────────────────────────────────────┘
```

#### Paso 2: Confirmar DOS Veces

**Primera confirmación:**
```
┌────────────────────────────────────────┐
│      ⚠️ ADVERTENCIA                    │
├────────────────────────────────────────┤
│ ¿Está SEGURO de borrar TODAS           │
│ las huellas?                           │
│                                        │
│ Esta acción NO se puede deshacer.      │
│                                        │
│    [Sí]              [No]              │
└────────────────────────────────────────┘
```

**Segunda confirmación:**
```
┌────────────────────────────────────────┐
│    ⚠️ ÚLTIMA CONFIRMACIÓN              │
├────────────────────────────────────────┤
│ Esta es su última oportunidad.         │
│                                        │
│ ¿Realmente desea BORRAR TODO?          │
│                                        │
│    [Sí]              [No]              │
└────────────────────────────────────────┘
```

**🔴 SOLO usar en caso de:**
- Reiniciar completamente el sistema
- Terminar período de registro (ej: fin de año escolar)
- Cambio total de personal

---

## 📥 Exportar Datos

### Exportar Registros de Asistencia

#### Opción 1: CSV (Compatible con Excel)

```
1. Ir a pestaña "📊 Registros"
2. Click en [📥 Exportar CSV]
3. Aparece mensaje con ubicación del archivo
```

Archivo generado: `registros_asistencia.csv`

#### Opción 2: Excel Directo

```
1. Ir a pestaña "📊 Registros"
2. Click en [📊 Exportar XLSX]
3. Aparece mensaje con ubicación del archivo
```

Archivo generado: `registros_asistencia.xlsx`

### Exportar Lista de Usuarios

```
1. Ir a pestaña "👥 Usuarios Registrados"
2. Click en [📥 Exportar Lista]
3. Se genera archivo con nombre único
```

Archivo generado: `usuarios_export_20251018_193045.csv`

**📋 Contenido del archivo:**
```
ID,Nombre,Fecha de Registro
101,Juan Pérez,2025-10-18 19:15:30
102,María García,2025-10-18 19:20:45
103,Carlos López,2025-10-18 19:25:12
```

### Abrir Archivos Exportados

**En Windows:**
```
1. Ir a carpeta del programa
2. Doble click en el archivo .csv o .xlsx
3. Se abre con Excel automáticamente
```

**En Excel:**
```
1. Abrir Excel
2. Archivo → Abrir
3. Seleccionar el archivo .csv o .xlsx
4. Si es CSV, elegir:
   - Delimitador: Coma
   - Codificación: UTF-8
```

---

## ❓ Preguntas Frecuentes

### Generales

**P: ¿Cuántas huellas puedo registrar?**  
R: Máximo **255 usuarios** (limitación del sensor DY50)

**P: ¿Los datos están seguros?**  
R: Sí, todo se almacena **localmente** en tu computadora. No hay conexión a internet.

**P: ¿Puedo usar cualquier dedo?**  
R: Sí, pero **debes usar el mismo dedo** que registraste. Recomendamos **dedo índice derecho**.

**P: ¿Qué pasa si se va la luz?**  
R: Las huellas **NO se pierden** (están en el sensor). Los registros del día se guardan en CSV.

### Enrolamiento

**P: ¿Por qué falla el enrolamiento?**  
R: Causas comunes:
- Dedo húmedo o sucio
- No presionar firme
- Cambiar de dedo entre capturas
- Dedo muy seco (aplicar crema)

**P: ¿Puedo cambiar el dedo registrado?**  
R: Sí, debes **eliminar** el ID antiguo y **enrolar** nuevamente con el nuevo dedo.

**P: ¿Qué ID asigno a cada persona?**  
R: Usa números consecutivos: 101, 102, 103... o número de empleado/estudiante.

### Verificación

**P: ¿Por qué no reconoce mi huella?**  
R: Puede ser:
- Dedo sucio o húmedo
- Usar dedo diferente al registrado
- Huella mal registrada (re-enrolar)
- Sensor sucio (limpiar con paño)

**P: ¿Qué significa "Confidence"?**  
R: Es el **nivel de certeza** del sistema (0-255). Valores > 100 son muy confiables.

**P: ¿Puedo marcar varias veces?**  
R: Sí, cada marca se registra con su hora exacta.

### Registros

**P: ¿Dónde se guardan los datos?**  
R: En archivos CSV/Excel en la **carpeta del programa**.

**P: ¿Puedo editar los registros?**  
R: Sí, abriendo el archivo CSV en Excel, pero **no es recomendable** (puede corromper datos).

**P: ¿Cómo hago backup?**  
R: Copiar los archivos:
- `registros_asistencia.csv`
- `usuarios.csv`
- `registros_asistencia.xlsx`

A una carpeta de respaldo o USB.

### Problemas Técnicos

**P: El programa no abre**  
R: 
1. Verificar que Python esté instalado
2. Reinstalar dependencias: `pip install pyserial pandas openpyxl`
3. Contactar soporte técnico

**P: No aparece ningún puerto COM**  
R:
1. Verificar cable USB conectado
2. Verificar que Arduino esté encendido (luz LED)
3. Instalar drivers CH340/FTDI si es necesario
4. Probar otro puerto USB de la PC

**P: Se desconecta solo**  
R:
1. Cable USB puede estar dañado (cambiar)
2. Puerto USB sin suficiente corriente (usar hub alimentado)
3. Verificar que no haya cortos en las conexiones

---

## 📞 Contacto y Soporte

### Soporte Técnico

- **Usuario:** ralvarengazGenera
- **Documentación técnica:** Ver `README.md`
- **Diagramas:** Ver `DIAGRAMAS.md`

### Antes de Solicitar Ayuda

✅ Verificar lista de chequeo:
- [ ] Cable USB conectado
- [ ] Arduino encendido (luz LED)
- [ ] Programa actualizado
- [ ] Revisé sección de Preguntas Frecuentes
- [ ] Probé desconectar/reconectar

### Información a Proporcionar

Al solicitar soporte, enviar:
1. Descripción del problema
2. Mensaje de error (si hay)
3. Capturas de pantalla
4. Contenido de pestaña "Log Serial"

---

## 📝 Glosario

| Término | Significado |
|---------|-------------|
| **Enrolar** | Registrar una huella nueva en el sistema |
| **Verificar** | Comprobar si una huella está registrada |
| **ID** | Número único que identifica a cada usuario |
| **Confidence** | Nivel de certeza de coincidencia (0-255) |
| **COM** | Puerto de comunicación serial |
| **Timeout** | Tiempo máximo de espera agotado |
| **Sensor** | Dispositivo que lee las huellas digitales |
| **Template** | Patrón matemático de una huella (no es imagen) |

---

## ✅ Resumen de Tareas Comunes

### Rutina Diaria

```
1. Encender computadora
2. Conectar Arduino por USB
3. Abrir programa
4. Conectar desde GUI
5. Los usuarios marcan asistencia
6. Al final del día: Exportar registros
7. Cerrar programa
```

### Rutina Semanal

```
1. Hacer backup de archivos CSV
2. Revisar registros en Excel
3. Limpiar sensor con paño suave
```

### Rutina Mensual

```
1. Verificar que todos los usuarios pueden marcar
2. Re-enrolar huellas que fallan constantemente
3. Exportar reporte mensual
```

---

**🎉 ¡Listo para usar el sistema!**

*Si tiene dudas, consulte las Preguntas Frecuentes o contacte soporte técnico.*

*Última actualización: 2025-10-18 19:36:30 UTC*