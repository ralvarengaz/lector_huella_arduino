/**
 * Sistema de Control de Asistencia - OPTIMIZADO PARA UNO
 * Versión: 3.0 - Ultra optimizada para Arduino UNO (2KB RAM)
 * 
 * OPTIMIZACIONES:
 * - Strings en PROGMEM (Flash en vez de RAM)
 * - Sin buffer grande de comandos
 * - Mensajes reducidos
 * - Variables optimizadas
 * 
 * CONEXIONES:
 * - Sensor DY50 TX  → Arduino D10
 * - Sensor DY50 RX  → Arduino D11
 * - Sensor DY50 VCC → Arduino 5V
 * - Sensor DY50 GND → Arduino GND
 * - Buzzer (+)      → Arduino D6
 */

#include <Adafruit_Fingerprint.h>
#include <SoftwareSerial.h>

// Configuración de pines
#define RX_PIN 10
#define TX_PIN 11
#define BUZZER_PIN 6

// Timeouts (milisegundos)
#define TIMEOUT_FINGER 15000
#define TIMEOUT_REMOVE 5000

// Comunicación con sensor
SoftwareSerial mySerial(RX_PIN, TX_PIN);
Adafruit_Fingerprint finger = Adafruit_Fingerprint(&mySerial);

// Variables globales (mínimas)
char cmdBuffer[32];  // Buffer pequeño para comandos
uint8_t bufferIndex = 0;

// Mensajes en Flash (PROGMEM) para ahorrar RAM
const char MSG_READY[] PROGMEM = "STATUS,READY";
const char MSG_SENSOR_OK[] PROGMEM = "STATUS,Sensor OK";
const char MSG_SENSOR_FAIL[] PROGMEM = "ERROR,Sensor no detectado";
const char MSG_PLACE[] PROGMEM = "STATUS,Coloque dedo";
const char MSG_REMOVE[] PROGMEM = "STATUS,Retire dedo";
const char MSG_AGAIN[] PROGMEM = "STATUS,Mismo dedo otra vez";
const char MSG_TIMEOUT[] PROGMEM = "STATUS,Timeout";
const char MSG_SUCCESS[] PROGMEM = "STATUS,Exitoso";

// Prototipos
void processCommand();
void enrollFinger(uint8_t id);
void verifyFinger();
void deleteFinger(uint8_t id);
void clearDatabase();
void testSensor();
void beep(uint8_t type);
void printProgmem(const char* str);
uint8_t doEnroll(uint8_t id);
int doVerify();
bool initSensor();

void setup() {
  Serial.begin(115200);
  while (!Serial);
  
  pinMode(BUZZER_PIN, OUTPUT);
  digitalWrite(BUZZER_PIN, LOW);
  
  // Intentar conectar sensor
  if (initSensor()) {
    printProgmem(MSG_SENSOR_OK);
    beep(1);
  } else {
    printProgmem(MSG_SENSOR_FAIL);
    beep(0);
  }
  
  printProgmem(MSG_READY);
}

void loop() {
  // Leer comandos byte a byte
  while (Serial.available() > 0) {
    char c = Serial.read();
    
    if (c == '\n') {
      cmdBuffer[bufferIndex] = '\0';
      processCommand();
      bufferIndex = 0;
    } 
    else if (c != '\r' && bufferIndex < 31) {
      cmdBuffer[bufferIndex++] = c;
    }
  }
}

/**
 * Inicializa sensor con auto-detección de baudrate
 */
bool initSensor() {
  uint32_t rates[] = {57600, 9600, 115200};
  
  for (uint8_t i = 0; i < 3; i++) {
    mySerial.begin(rates[i]);
    delay(100);
    
    if (finger.verifyPassword()) {
      finger.getTemplateCount();
      Serial.print(F("STATUS,Huellas:"));
      Serial.println(finger.templateCount);
      return true;
    }
  }
  return false;
}

/**
 * Imprime string desde PROGMEM
 */
void printProgmem(const char* str) {
  char c;
  while ((c = pgm_read_byte(str++))) {
    Serial.write(c);
  }
  Serial.println();
}

/**
 * Procesa comando recibido
 */
void processCommand() {
  // PING
  if (strcmp(cmdBuffer, "PING") == 0) {
    printProgmem(MSG_READY);
    return;
  }
  
  // TEST
  if (strcmp(cmdBuffer, "TEST") == 0) {
    testSensor();
    return;
  }
  
  // CLEAR
  if (strcmp(cmdBuffer, "CLEAR") == 0) {
    clearDatabase();
    return;
  }
  
  // VERIFY
  if (strcmp(cmdBuffer, "VERIFY") == 0) {
    verifyFinger();
    return;
  }
  
  // ENROLL,id,nombre
  if (strncmp(cmdBuffer, "ENROLL,", 7) == 0) {
    uint8_t id = atoi(cmdBuffer + 7);
    if (id > 0 && id <= 255) {
      enrollFinger(id);
    } else {
      Serial.println(F("ERROR,ID 1-255"));
    }
    return;
  }
  
  // DELETE,id
  if (strncmp(cmdBuffer, "DELETE,", 7) == 0) {
    uint8_t id = atoi(cmdBuffer + 7);
    if (id > 0) {
      deleteFinger(id);
    }
    return;
  }
  
  Serial.println(F("ERROR,Comando invalido"));
}

/**
 * Test del sensor
 */
void testSensor() {
  Serial.println(F("STATUS,Test 15 seg"));
  
  if (!finger.verifyPassword()) {
    Serial.println(F("STATUS,Sin comunicacion"));
    Serial.println(F("STATUS,Verifique TX->D10 RX->D11"));
    beep(0);
    return;
  }
  
  Serial.println(F("STATUS,Coloque dedo"));
  
  unsigned long start = millis();
  while (millis() - start < 15000) {
    if (finger.getImage() == FINGERPRINT_OK) {
      Serial.println(F("STATUS,Dedo detectado OK"));
      beep(1);
      return;
    }
    delay(100);
  }
  
  Serial.println(F("STATUS,No se detecto dedo"));
  beep(0);
}

/**
 * Enrola nueva huella
 */
void enrollFinger(uint8_t id) {
  Serial.print(F("STATUS,Enrolando ID "));
  Serial.println(id);
  
  uint8_t result = doEnroll(id);
  
  if (result == FINGERPRINT_OK) {
    Serial.print(F("ENROLL_OK,"));
    Serial.println(id);
    beep(1);
  } else {
    Serial.print(F("ENROLL_FAIL,"));
    Serial.println(result);
    beep(0);
  }
}

/**
 * Proceso de enrolamiento optimizado
 */
uint8_t doEnroll(uint8_t id) {
  // CAPTURA 1
  printProgmem(MSG_PLACE);
  beep(2);
  
  unsigned long start = millis();
  uint8_t p = FINGERPRINT_NOFINGER;
  
  while (p != FINGERPRINT_OK) {
    p = finger.getImage();
    if (millis() - start > TIMEOUT_FINGER) {
      printProgmem(MSG_TIMEOUT);
      return FINGERPRINT_TIMEOUT;
    }
    if (p == FINGERPRINT_NOFINGER) {
      delay(50);
    } else if (p != FINGERPRINT_OK) {
      return p;
    }
  }
  
  Serial.println(F("STATUS,Capturada"));
  
  p = finger.image2Tz(1);
  if (p != FINGERPRINT_OK) return p;
  
  // RETIRAR DEDO
  printProgmem(MSG_REMOVE);
  beep(2);
  delay(1000);
  
  start = millis();
  while (finger.getImage() != FINGERPRINT_NOFINGER) {
    if (millis() - start > TIMEOUT_REMOVE) {
      delay(500);
      start = millis();
    }
    delay(100);
  }
  
  // CAPTURA 2
  printProgmem(MSG_AGAIN);
  beep(2);
  
  p = FINGERPRINT_NOFINGER;
  start = millis();
  
  while (p != FINGERPRINT_OK) {
    p = finger.getImage();
    if (millis() - start > TIMEOUT_FINGER) {
      printProgmem(MSG_TIMEOUT);
      return FINGERPRINT_TIMEOUT;
    }
    if (p == FINGERPRINT_NOFINGER) {
      delay(50);
    } else if (p != FINGERPRINT_OK) {
      return p;
    }
  }
  
  Serial.println(F("STATUS,Capturada 2"));
  
  p = finger.image2Tz(2);
  if (p != FINGERPRINT_OK) return p;
  
  // CREAR MODELO
  Serial.println(F("STATUS,Creando modelo"));
  p = finger.createModel();
  if (p != FINGERPRINT_OK) {
    Serial.println(F("STATUS,No coinciden"));
    return p;
  }
  
  // GUARDAR
  Serial.println(F("STATUS,Guardando"));
  p = finger.storeModel(id);
  if (p == FINGERPRINT_OK) {
    printProgmem(MSG_SUCCESS);
  }
  
  return p;
}

/**
 * Verifica huella
 */
void verifyFinger() {
  printProgmem(MSG_PLACE);
  
  int id = doVerify();
  
  if (id > 0) {
    Serial.print(F("VERIFY_OK,"));
    Serial.print(id);
    Serial.print(F(","));
    Serial.println(finger.confidence);
    beep(1);
  } else if (id == 0) {
    Serial.println(F("VERIFY_FAIL,No coincide"));
    beep(0);
  } else {
    Serial.println(F("VERIFY_FAIL,Error"));
    beep(0);
  }
}

/**
 * Proceso de verificación
 */
int doVerify() {
  unsigned long start = millis();
  uint8_t p = FINGERPRINT_NOFINGER;
  
  while (p != FINGERPRINT_OK) {
    p = finger.getImage();
    if (millis() - start > TIMEOUT_FINGER) {
      printProgmem(MSG_TIMEOUT);
      return -1;
    }
    if (p == FINGERPRINT_NOFINGER) {
      delay(50);
    } else if (p != FINGERPRINT_OK) {
      return -1;
    }
  }
  
  p = finger.image2Tz();
  if (p != FINGERPRINT_OK) return -1;
  
  p = finger.fingerSearch();
  if (p == FINGERPRINT_OK) {
    Serial.print(F("STATUS,Encontrada ID "));
    Serial.println(finger.fingerID);
    return finger.fingerID;
  } else if (p == FINGERPRINT_NOTFOUND) {
    return 0;
  }
  
  return -1;
}

/**
 * Elimina huella
 */
void deleteFinger(uint8_t id) {
  Serial.print(F("STATUS,Borrando "));
  Serial.println(id);
  
  uint8_t p = finger.deleteModel(id);
  
  if (p == FINGERPRINT_OK) {
    Serial.print(F("DELETE_OK,"));
    Serial.println(id);
    beep(1);
  } else {
    Serial.print(F("DELETE_FAIL,"));
    Serial.println(p);
    beep(0);
  }
}

/**
 * Borra base de datos
 */
void clearDatabase() {
  Serial.println(F("STATUS,Borrando todo"));
  
  uint8_t p = finger.emptyDatabase();
  
  if (p == FINGERPRINT_OK) {
    Serial.println(F("CLEAR_OK"));
    beep(1);
    delay(100);
    beep(1);
  } else {
    Serial.print(F("ERROR,"));
    Serial.println(p);
    beep(0);
  }
}

/**
 * Buzzer optimizado
 * type: 0=error, 1=ok, 2=progress
 */
void beep(uint8_t type) {
  if (type == 0) {
    // Error
    tone(BUZZER_PIN, 500, 200);
    delay(250);
    tone(BUZZER_PIN, 400, 200);
    delay(250);
  } else if (type == 1) {
    // OK
    tone(BUZZER_PIN, 2000, 100);
    delay(150);
  } else {
    // Progress
    tone(BUZZER_PIN, 1500, 50);
    delay(100);
  }
  noTone(BUZZER_PIN);
}