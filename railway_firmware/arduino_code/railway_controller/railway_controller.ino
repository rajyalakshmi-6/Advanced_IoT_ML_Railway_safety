// #include <SoftwareSerial.h> // Removed as we are using Hardware Serial (0,1)
#include <LiquidCrystal.h>

// Pin Definitions
#define FIRE_SENSOR_PIN 3
#define BUZZER_PIN 4
#define RELAY_PIN 5 // Pump connected to Pin 5
#define MOTOR_PIN 7 // Train Motor

// LCD Connection: RS=13, E=12, D4=11, D5=10, D6=9, D7=8
LiquidCrystal lcd(13, 12, 11, 10, 9, 8);

// Hardware Serial (Pins 0 and 1) is now used for BOTH:
// 1. Receiving 'C' commands from Python (PC)
// 2. Sending Alert messages to NodeMCU (ESP8266)
// Connection: Arduino TX(1) -> NodeMCU RX(D7/GPIO13 or RX) 
// Note: Disconnect NodeMCU from Pin 0/1 while uploading code to Arduino!

// Variables
bool crackDetected = false;
bool fireDetected = false;

void setup() {
  Serial.begin(9600); 

  pinMode(FIRE_SENSOR_PIN, INPUT);
  pinMode(BUZZER_PIN, OUTPUT);
  pinMode(RELAY_PIN, OUTPUT);
  pinMode(MOTOR_PIN, OUTPUT);
  
  digitalWrite(RELAY_PIN, LOW); // Initialize Pump OFF
  digitalWrite(MOTOR_PIN, HIGH); // Initialize Train ON (Assume Normal initially)

  
  // LCD Setup
  lcd.begin(16, 2);
  lcd.print("Railway Safety");
  lcd.setCursor(0, 1);
  lcd.print("System Active");
  delay(2000);
  lcd.clear();
  
  Serial.println("System Initialized"); 
}

void loop() {
  // 1. Read Commands from NodeMCU (via Serial)
  if (Serial.available()) {
    String data = Serial.readStringUntil('\n'); // Read line: "1,0.95" or "0,0.22"
    data.trim(); // Remove any leading/trailing whitespace including \r
    
    // Simple parsing
    int commaIndex = data.indexOf(',');
    if (commaIndex > 0) {
        String statusStr = data.substring(0, commaIndex);
        String confStr = data.substring(commaIndex + 1);
        
        statusStr.trim();
        confStr.trim();

        if (statusStr == "1") {
            crackDetected = true;
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("CRACK DETECTED");
            lcd.setCursor(0, 1);
            lcd.print("Conf: " + confStr);
            digitalWrite(BUZZER_PIN, HIGH);
            digitalWrite(MOTOR_PIN, LOW); // Stop Train
        } 
        else if (statusStr == "0") {
            crackDetected = false;
            digitalWrite(BUZZER_PIN, LOW);
            lcd.clear();
            lcd.setCursor(0, 0);
            lcd.print("Normal Track");
            lcd.setCursor(0, 1);
            lcd.print("Conf: " + confStr);
            digitalWrite(MOTOR_PIN, HIGH); // Run Train
        }
    }
  }

  // 2. Fire Detection
  int fireVal = digitalRead(FIRE_SENSOR_PIN);
  if (fireVal == LOW) { 
     fireDetected = true;
     digitalWrite(RELAY_PIN, HIGH); // Turn Pump ON
     lcd.clear();
     lcd.print("FIRE DETECTED");
     digitalWrite(BUZZER_PIN, HIGH);
  } else {
     fireDetected = false;
     // Only turn off pump if fire is gone. 
     // Crack doesn't affect the pump, but it does affect the buzzer.
     digitalWrite(RELAY_PIN, LOW); 
     
     // If no fire and no crack, ensure buzzer is off
     if (!crackDetected) {
         digitalWrite(BUZZER_PIN, LOW);
     }
  }

  delay(50); // Faster response loop
}

void triggerAlert(String msg) {
  lcd.clear();
  lcd.print("ALERT!");
  lcd.setCursor(0, 1);
  lcd.print(msg);

  digitalWrite(BUZZER_PIN, HIGH);
  delay(2000); 
  digitalWrite(BUZZER_PIN, LOW);
  
  // Send to NodeMCU via Hardware Serial (Pin 1)
  Serial.println(msg); 
  
  delay(1000); // Keep message on screen for a bit
  lcd.clear();
}
