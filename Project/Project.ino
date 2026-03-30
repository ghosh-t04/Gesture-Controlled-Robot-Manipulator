#include <Servo.h>

Servo servo1; // Gripper
Servo servo2; // Up/Down
Servo servo3; // Front/Back
Servo servo4; // Base

String inputString = "";

void setup() {
  Serial.begin(9600);

  servo1.attach(3);   // Gripper
  servo2.attach(5);   // Up/Down
  servo3.attach(6);   // Front/Back
  servo4.attach(9);  // Base

  // Initial positions
  servo1.write(0);
  servo2.write(90);
  servo3.write(90);
  servo4.write(90);
}

void loop() {
//   while (Serial.available()) {
//     char c = Serial.read();
//     if (c == '\n') {
//       processCommand(inputString);
//       inputString = "";
//     } else {
//       inputString += c;
//     }
//   }
// }

// void processCommand(String command) {
//   if (command.startsWith("servo1=")) {
//     int angle = command.substring(7).toInt();
//     servo1.write(angle);
//   }
//   else if (command.startsWith("servo2=")) {
//     int angle = command.substring(7).toInt();
//     servo2.write(angle);
//   }
//   else if (command.startsWith("servo3=")) {
//     int angle = command.substring(7).toInt();
//     servo3.write(angle);
//   }
//   else if (command.startsWith("servo4=")) {
//     int angle = command.substring(7).toInt();
//     servo4.write(angle);
//   }
  servo1.write(90);
}
