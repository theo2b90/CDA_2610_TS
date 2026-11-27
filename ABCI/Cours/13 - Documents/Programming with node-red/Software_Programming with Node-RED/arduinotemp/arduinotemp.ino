/*---------------------------------------------------------
 * This program received the ambient temperature from a
 * LM35DZ tye analog temperature sensor connected to pin
 * A0 of the Arduino Uno. The temperature is sent to
 * port 3 in serial form at 9600 Baud
 * 
 * File: ArduinoTemp
 *---------------------------------------------------------*/
#include <SoftwareSerial.h>
SoftwareSerial MySerial(2, 3);                  // RX, TX                   
float mV, T;
char Temp[10];

void setup() 
{
  MySerial.begin(9600);
}

void loop() 
{
  int sensor = analogRead(A0);                  // Read temperature
  mV = sensor * 5000.0 / 1024.0;                // in mV
  T = mV / 10.0;                                // in Centigrade
  dtostrf(T, 4,2,Temp);                         // Convert to string
  MySerial.print("T=");                         // Display T=
  MySerial.print(Temp);                         // Display Value
  MySerial.println("C");                        // Display C
  delay(5000);                                  // Wait 5 secs
}
