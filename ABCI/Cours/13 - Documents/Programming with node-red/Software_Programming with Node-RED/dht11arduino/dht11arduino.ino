#include <DHT.h>
#define DHTPin 3                              // DHT11 pin
#define DHTType DHT11                         // DHT11 type
DHT dht(DHTPin, DHTType);                     // Initialize

String Humidity, Temperature;
float Hum, Temp;

void setup() 
{
  Serial.begin(9600);                         // Start serial
  dht.begin();                                // Initialzie DHT11
}

void loop() 
{
    Hum = dht.readHumidity();                 // Get humidity
    Temp= dht.readTemperature();              // Get temperature
    Humidity = String(Hum);                    // To string
    Temperature = String(Temp);               // To string
    Serial.print(Humidity);                   // Send to serial port
    Serial.print(",");                        // Insert comma
    Serial.println(Temperature);              // Send to serial port
    delay(5000);                              //5 seconds delay 
}
