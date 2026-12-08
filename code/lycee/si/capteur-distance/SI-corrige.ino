// Version corrigée du montage « capteur de distance » (archive 1G1).
// L'original SI.ino contient une accolade en trop dans loop() : le code ne
// compilait pas tel quel. Cette version remet la structure Arduino standard.
//
// HC-SR04 : Trig -> D13, Echo -> D12, LED -> D3.

const int Trig = 13;
const int Echo = 12;
const int Led = 3;

long temps = 0;
int distance = 0;

void setup() {
  Serial.begin(9600);
  pinMode(Trig, OUTPUT);
  pinMode(Echo, INPUT);
  pinMode(Led, OUTPUT);
}

void loop() {
  // Impulsion de 10 µs sur Trig pour déclencher la mesure.
  digitalWrite(Trig, LOW);
  delayMicroseconds(2);
  digitalWrite(Trig, HIGH);
  delayMicroseconds(10);
  digitalWrite(Trig, LOW);

  temps = pulseIn(Echo, HIGH);
  distance = temps / 59; // conversion µs -> cm (aller-retour du son)

  Serial.print("La distance est de : ");
  Serial.print(temps);
  Serial.println(" us");
  Serial.print("La distance en cm est de : ");
  Serial.print(distance);
  Serial.println(" cm");

  // Plus l'obstacle est proche, plus la LED clignote vite.
  if (distance <= 5) {
    digitalWrite(Led, HIGH);
  } else if (distance <= 10) {
    digitalWrite(Led, HIGH);
    delay(40);
    digitalWrite(Led, LOW);
    delay(40);
  } else if (distance <= 20) {
    digitalWrite(Led, HIGH);
    delay(200);
    digitalWrite(Led, LOW);
    delay(200);
  } else if (distance <= 30) {
    digitalWrite(Led, HIGH);
    delay(1000);
    digitalWrite(Led, LOW);
    delay(1000);
  } else {
    digitalWrite(Led, LOW);
    delay(100);
  }
}
