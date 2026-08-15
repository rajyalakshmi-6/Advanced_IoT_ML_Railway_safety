#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>

// WiFi Credentials
const char* ssid = "BATCH43";
const char* password = "1234567890";

// ThingSpeak Config
const char* thingSpeakHost = "api.thingspeak.com";
const String channelID = "3233103";
// URL: http://api.thingspeak.com/channels/3233103/feeds/last.json

unsigned long lastCheckTime = 0;
const unsigned long checkInterval = 5000; // Check every 5 seconds (be gentle with API)

void setup() {
  Serial.begin(9600);
  delay(1000); 
  Serial.println("\n\n--- IoT Notifier Starting ---");
  
  pinMode(LED_BUILTIN, OUTPUT);
  
  Serial.print("Connecting to WiFi: ");
  Serial.println(ssid);
  
  WiFi.begin(ssid, password);
  
  int timeout = 0;
  while (WiFi.status() != WL_CONNECTED && timeout < 40) {
    digitalWrite(LED_BUILTIN, LOW);
    delay(250);
    digitalWrite(LED_BUILTIN, HIGH);
    delay(250);
    Serial.print(".");
    timeout++;
  }
  
  if (WiFi.status() == WL_CONNECTED) {
    Serial.println("\nWiFi Connected!");
    Serial.print("IP Address: ");
    Serial.println(WiFi.localIP());
    digitalWrite(LED_BUILTIN, LOW); // LED ON (Connected)
  } else {
    Serial.println("\nWiFi Connection Failed! Check credentials.");
  }
}

void loop() {
  if (millis() - lastCheckTime > checkInterval) {
    checkThingSpeakUpdates();
    lastCheckTime = millis();
  }
}

void checkThingSpeakUpdates() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("WiFi Disconnected! Retrying...");
    WiFi.begin(ssid, password);
    return;
  }

  WiFiClient client;
  HTTPClient http;

  // Use JSON endpoint to get all fields in one request
  String url = "http://" + String(thingSpeakHost) + "/channels/" + channelID + "/feeds/last.json";

  Serial.print("Fetching: ");
  Serial.println(url);

  if (http.begin(client, url)) {
    int httpCode = http.GET();

    if (httpCode == HTTP_CODE_OK) {
      String payload = http.getString();
      Serial.println("Received: " + payload);

      // Simple JSON parsing without external library
      // Target: "field1":"X" and "field2":"Y"
      
      String statusVal = "0";
      String confVal = "0.00";

      int f1Idx = payload.indexOf("\"field1\":\"");
      if (f1Idx != -1) {
        statusVal = payload.substring(f1Idx + 10, payload.indexOf("\"", f1Idx + 10));
      }

      int f2Idx = payload.indexOf("\"field2\":\"");
      if (f2Idx != -1) {
        confVal = payload.substring(f2Idx + 10, payload.indexOf("\"", f2Idx + 10));
      }

      // Send to Arduino: "status,confidence\n"
      Serial.print(statusVal);
      Serial.print(",");
      Serial.println(confVal); 
      
      Serial.println("Data sent to Arduino.");

    } else {
      Serial.print("HTTP GET failed, error: ");
      Serial.println(http.errorToString(httpCode));
    }
    http.end();
  } else {
    Serial.println("Unable to connect to ThingSpeak");
  }
}
