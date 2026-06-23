# lentorata_regressio
Python: lasketaan arvio kuulan laskeutumispaikasta lentoradan paikkatietojen perusteella

Kuulantyönnön pituuden ennustaminen polynomiregression avulla

Ohjelma analysoi konenäkölaitteiston keräämää mittausdataa kuulantyönnöstä ja ennustaa kuulan laskeutumispaikan x-koordinaatin.

Tiedostossa mittaus.csv on yhden kuulantyöntösuorituksen kuulan lentoradan koordinaatit mitattuna 50 ms välein. Ohjelma lukee esikäsitellyt mittaustulokset CSV-tiedostosta, sovittaa dataan toisen asteen polynomikäyrän ja laskee sen nollakohdan — eli pisteen, jossa kuula palaa kentän pinnan tasolle (y = 0). Ohjelma ilmoittaa tuloksen kahden desimaalin tarkkuuteen pyöristettynä sekä tarkan tuloksen.

Projekti opetti, miten polynomiregressiota voidaan soveltaa fysikaaliseen ongelmaan. Opin yhdistämään datan lukemisen, matemaattisen mallintamisen ja tulosten tulkinnan yhtenäiseksi kokonaisuudeksi.

Käytetyt teknologiat

Python
NumPy
pandas
scikit-learn
