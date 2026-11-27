/******************************************************************
 *           ESP8266 NodeMCU MQTT PROGRAM
 *           ============================
 * In this program a push-button switch is conencted to port
 * GPIO 2 of the Raspberry Pi. Similarly, an LED is connected
 * to port GPIO 2 of the NodeMCU. Pressing the button toggles
 * the LED.
 * 
 * Author: Dogan Ibrahim
 * File  : esp8266mqtt
 * Date  : December 2020
 * 
 ******************************************************************/
#include <ESP8266WiFi.h>
#include <PubSubClient.h>

const char* ssid = "BTHomeSpot-XNH";                // WiFi SSID
const char* password = "49345abaeb";               // WiFi password
const char* mqtt_server = "192.168.1.202";          // Raspberry Pi IP
const byte LED = 2;                                 // LED pin
const char *ID = "Example_LED";
const char *Topic = "kitchen/light/";               // MQTT TOPIC

WiFiClient wclient;
PubSubClient client(wclient);

//
// Connect to local Wi-Fi router. This function connects the
// NodeMCU to the local WiFi router. Because the Serial Monitor
// is enabled, we can see the progress in the monitor
//
void setup_wifi() 
{
    Serial.print("\nESP32 NodeMCU connecting to: ");
    Serial.println(ssid);
    WiFi.begin(ssid, password);

    while (WiFi.status() != WL_CONNECTED) 
    {
          delay(500);
          Serial.print(".");
    }
    Serial.println("\nConnected to Wi-Fi");
}


//
// This is the setup routine. Here the Serial Monitor is enabled,
// Button is configured as digital input, and the WiFi is setup.
// Notice that the MQTT server (Raspberry Pi) operate on port 1883
// The callback routine is called callback
//
void setup() 
{
      Serial.begin(115200);                       // Enable Serial Monitor
      pinMode(LED, OUTPUT);                       // Button is input
      delay(100);                                 // Small delay
      setup_wifi();                               // Setup WiFi
      client.setServer(mqtt_server, 1883);        // Define client
      client.setCallback(callback);
}


//
// Reconnect to client if the connection is lost
//
void reconnect() 
{
    while (!client.connected()) 
    {
          Serial.print("Attempting MQTT connection...");
          if (client.connect(ID)) 
          {
              Serial.println("connected");
              Serial.print("Publishing to: ");
              Serial.println(Topic);
              Serial.println('\n');
              client.subscribe(Topic);
          } 
          else 
          {
              Serial.println(" Trying to connect again in 5 seconds");
              delay(5000);
          }
    }
}

//
// This is the callback routine. The program jumps here when a message
// is received by the NodeMCU (subscriber). Turn ON/OFF the LED based
// on the received message (i.e. command)
//
void callback(char *topic, byte* payload, unsigned int length)
{
  Serial.print("New message arrived - Topic:");
  Serial.println(Topic);
  for(int j = 0; j < length; j++)
  {
    Serial.print((char)payload[j]);
  }
  Serial.println();
  if((char)payload[0] == '1')
  {
    digitalWrite(LED, HIGH);
  }
  else
  {
    digitalWrite(LED, LOW);
  }
}

//
// Main program loop. If client gets disconnected, re-connect
//
void loop() 
{
      if (!client.connected()) reconnect();
      client.loop();
}
