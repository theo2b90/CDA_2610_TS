#include "HardwareSerial.h"
#define RXD 23
#define TXD 22

HardwareSerial Ser(1);
String buffer;
#define LED 21

void setup() 
{
    pinMode(LED, OUTPUT);
    Ser.begin(9600, SERIAL_8N1, RXD, TXD);  
}

void loop() 
{
    while(Ser.available() > 0)
    {
      buffer = Ser.readStringUntil('#');
      if(buffer[0] == 'O' && buffer[1] == 'N')
          digitalWrite(LED, HIGH);
      else if(buffer[0] == 'O' && buffer[1] == 'F' && buffer[2] == 'F')
          digitalWrite(LED, LOW);
     }
}
