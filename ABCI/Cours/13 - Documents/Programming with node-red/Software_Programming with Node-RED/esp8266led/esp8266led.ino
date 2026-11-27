  int LED = 16;
  void setup() 
  {
      pinMode(LED, OUTPUT);
  }

  void loop() 
  {
      digitalWrite(LED, HIGH);      // LED ON
      delay(1000);                  // Wait one second
      digitalWrite(LED, LOW);       // LED OFF
      delay(1000);                  // Wait one second
  }
