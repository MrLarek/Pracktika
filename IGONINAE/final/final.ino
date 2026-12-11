#include <Servo.h>

// Пины
const int PIN_LEFT  = A0;   // левый фоторезистор (делитель с 10 кОм)
const int PIN_RIGHT = A1;   // правый фоторезистор
const int PIN_SERVO = 9;    // сигнал сервопривода

const int ANGLE_MIN = 10;
const int ANGLE_MAX = 170;
const unsigned long SEND_PERIOD_MS = 50;

Servo servo;
String rxBuffer = "";
unsigned long lastSend = 0;

void setup() {
  Serial.begin(9600);
  servo.attach(PIN_SERVO);
  servo.write(150);          // стартовое положение по центру
}

void handleCommand(const String &cmd) {
  // Команда от программы: A<угол>, например A90
  if (cmd.length() > 1 && cmd.charAt(0) == 'A') {
    int angle = cmd.substring(1).toInt();
    angle = constrain(angle, ANGLE_MIN, ANGLE_MAX);
    servo.write(angle);
  }
}

void loop() {
  // 1. Принимаем команды поворота
  while (Serial.available() > 0) {
    char c = Serial.read();
    if (c == '\n') {
      handleCommand(rxBuffer);
      rxBuffer = "";
    } else if (c != '\r') {
      rxBuffer += c;
      if (rxBuffer.length() > 16) rxBuffer = "";
    }
  }

  // 2. Отправляем показания: "лево,право" (0..1023)
  unsigned long now = millis();
  if (now - lastSend >= SEND_PERIOD_MS) {
    lastSend = now;
    Serial.print(analogRead(PIN_LEFT));
    Serial.print(',');
    Serial.println(analogRead(PIN_RIGHT));
  }
}