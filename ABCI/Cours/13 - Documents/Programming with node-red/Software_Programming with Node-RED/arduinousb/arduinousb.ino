/*---------------------------------------------------------
 * This program receives the temperature and humidity data
 * from the Raspberry Pi over a USB link at 9600 Baud.
 * The temperature and humidity are displayed on an LCD
 * 
 * File: Arduinousb
 *---------------------------------------------------------*/
#include <LiquidCrystal.h>                      // LCD library
LiquidCrystal lcd(8,9,4,5,6,7);                 // LCD connections                

void setup() 
{
  Serial.begin(9600);                         // Start serial
  lcd.begin(16,2);                              // Init LCD
  lcd.print("Arduino");                         // Display Arduino
  delay(1000);                                  // Wait 1 second
}

void loop() 
{
  if(Serial.available() > 0)                        // Data available?
  {
        lcd.clear();                                  // Clear LCD
        String s1 = Serial.readStringUntil('#');
        int comma = s1.indexOf(',');                  // Position of comma
        String Temperature = s1.substring(0, comma);
        String Humidity = s1.substring(comma+1);
        lcd.setCursor(0,0);                           // Cursor at 0,0
        lcd.print("T=");                              // Display T=
        lcd.print(Temperature);                       // Display Temp
        lcd.print("C");                               // Display C
        lcd.setCursor(0,1);                           // Cursor at 0,1
        lcd.print("H=");                              // Display H=
        lcd.print(Humidity);                          // Display humidity
        lcd.print("%");                               // Display %
  }
}
