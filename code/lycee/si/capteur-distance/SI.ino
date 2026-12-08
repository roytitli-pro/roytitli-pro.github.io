int Trig = 13;
int Echo = 12;
int Temps;
int Distance;

void setup()
{
Serial.begin(9600);
  
pinMode(Trig, OUTPUT);
pinMode(Echo, INPUT);

pinMode(3, OUTPUT);
}

void loop()
{{
digitalWrite(Trig, HIGH);
delayMicroseconds(10);
digitalWrite(Trig, LOW);
Temps = pulseIn(Echo, HIGH);
Distance = Temps/ 59;
  
Serial.print("La Distance est de : ");
Serial.print(Temps);
Serial.println(" µs");
Serial.print("La Distance en cm est de : ");
Serial.print(Distance);
Serial.println(" cm");
  
//delay (500);
}
if(Distance<=5.0)
{
digitalWrite(3,HIGH);
}

else if (Distance<=10.0 && Distance>5.0)
{
digitalWrite(3, HIGH);
delay(40);
digitalWrite(3, LOW);
delay(40);
}
else if (Distance>10.0 && Distance<=20.0)
{
digitalWrite(3, HIGH);
delay(200);
digitalWrite(3, LOW);
delay(200);
}
else if (Distance>20.0 && Distance<=30.0)
{
digitalWrite(3, HIGH);
delay(1000);
digitalWrite(3, LOW);
delay(1000);
}}

