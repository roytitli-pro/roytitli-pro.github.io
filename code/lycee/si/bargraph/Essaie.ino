int signal = A0;
float Vall;
float Val2;
void setup()
{
  Serial.begin(9600);
  pinMode(signal, INPUT);
  pinMode(2, OUTPUT);
  pinMode (3, OUTPUT);
  pinMode (4, OUTPUT);
  pinMode (5, OUTPUT);
  pinMode (6, OUTPUT);
}
void loop()
{
  Vall = analogRead(signal);
  Val2 = (Vall * 5) /1023;
  Serial.print("Valeur numerique = ");
  Serial.println(Vall);
  Serial.print ("Valeur physique = ");
  Serial.print(Val2);
  Serial.println(" V");
  delay (1000);
  
  if (Val2 >= 1){
    digitalWrite(2, HIGH);}
  else {digitalWrite (2, LOW);}
 
  if (Val2 >= 2){
    digitalWrite(3, HIGH);}
  else {digitalWrite (3, LOW);}
  if (Val2 >= 3){
    digitalWrite(4, HIGH);}
  else {digitalWrite (4, LOW);}
  if (Val2 >= 4){
    digitalWrite(5, HIGH);}
  else {digitalWrite (5, LOW);}
  if (Val2 >= 5){
    digitalWrite(6, HIGH);}
  else {digitalWrite (6, LOW);}
}
