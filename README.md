# Autocomplete-hakukone Trie-tietorakenteella

## Kuvaus

Projekti on autocomplete-hakukone, joka ehdottaa sanoja käyttäjän kirjoittaman prefiksin perusteella. Ohjelma käyttää Trie-nimistä tietorakennetta, eli prefix-puu. Trien valitsin koska se soveltuu hyvin tilanteisiin, joissa täytyy etsiä nopeasti kaikki sanat, jotka alkavat tietyllä kirjainjonolla.

Ohjelma palauttaa käyttäjän syöttämän prefiksin perusteella rajatun määrän ehdotuksia. Näistä palautetaan aina k kappaletta yleisimpiä sanoja, jolloin harvinaiset sanat eivät nouse ehdotuksiksi ennen yleisempiä vaihtoehtoja.

---

## Miten ohjelma toimii

Kun ohjelma käynnistyy, se lukee ensin sanalistan tekstitiedostosta. Tiedosto sisältää kymmenentuhatta englanninkielistä sanaa, joista jokainen on omalla rivillään. Näistä sanoista muodostetaan ohjelman käyttämä tietorakenne.

Sanat lisätään Trie-puuhun kirjain kerrallaan. Puun idea on se, että saman alun jakavat sanat käyttävät samaa polkua. Jos esimerkiksi sanat _cat_ ja _car_ lisätään puuhun, ne jakavat kaksi ensimmäistä kirjainta ennen kuin polut erkanevat toisistaan.

Rakenteesta esim:

```
c
├─ a
│  ├─ t
│  └─ r
└─ o
   └─ w
```

Kun käyttäjä kirjoittaa prefiksin, ohjelma kulkee puussa kirjaimia vastaavaa reittiä pitkin. Jos reitti löytyy, kyseisen solmun alapuolelta etsitään kaikki mahdolliset sanat. Jos prefiksiä vastaavaa polkua ei ole, ohjelma tietää heti, ettei ehdotuksia ole olemassa.

Kaikkia mahdollisia sanoja ei kuitenkaan palauteta sellaisenaan. Hakuprosessin aikana ylläpidetään pientä kekorakennetta (heap), johon tallennetaan vain parhaat ehdotukset. Jokaisella sanalla on frekvenssiarvo, joka kuvaa sanan yleisyyttä. Heapin avulla voidaan pitää muistissa vain k kappaletta suurimman frekvenssin sanoja samalla kun puuta käydään läpi.

Kun koko alipuuta vastaava haku on valmis, heapista muodostetaan lopullinen lista ehdotuksista ja ne tulostetaan käyttäjälle frekvenssin mukaan järjestettynä.

---

## Dataset

Dataset on julkisesti saatavilla seuraavasta osoitteesta:

https://github.com/first20hours/google-10000-english/blob/master/google-10000-english.txt

Yksi sana per rivi

Kun dataset ladataan, jokaiselle sanalle annetaan frekvenssiarvo. Tässä toteutuksessa frekvenssi määräytyy sanan sijainnin perusteella listassa. Listan alussa olevia sanoja pidetään yleisempinä kuin listan lopussa olevia.

---

## Aikavaativuus

Trie-rakenteen yksi keskeinen etu on tehokas hakuaika prefiksien perusteella.

Kun sana lisätään Trie-puuhun, jokainen kirjain käsitellään kerran. Tämän vuoksi lisäysoperaation aikavaativuus on verrannollinen sanan pituuteen.

```
O(L)
```

missä L tarkoittaa sanan pituutta.

Kun käyttäjä tekee haun, ensimmäinen vaihe on kulkea puussa prefiksin kirjaimia vastaava polku. Tämä vaihe on verrannollinen prefiksin pituuteen.

```
O(P)
```

missä P on prefiksin pituus.

Varsinainen autocomplete-haku tapahtuu prefiksiä vastaavan solmun alipuussa. Tässä vaiheessa käydään läpi kaikki mahdolliset jatkot kyseiselle prefiksille. Samalla pidetään yllä heap-rakennetta, joka säilyttää vain parhaat ehdotukset.

Kokonaisaikavaativuus voidaan esittää muodossa

```
O(P + N log k)
```

missä P tarkoittaa prefiksin pituutta, N tutkittavien solmujen määrää prefiksin alipuussa ja k palautettavien ehdotusten määrää.

---

## Projektin rakenne

Projektin tiedostorakenne on seuraava:

```
autocomplete-trie/
│
├── main.py
├── trie.py
├── dataset_loader.py
│
├── data/
│   └── google-10000-english.txt
│
└── README.md
```

Tiedosto `trie.py` sisältää varsinaisen Trie-tietorakenteen toteutuksen.
`dataset_loader.py` huolehtii sanalistan lukemisesta ja frekvenssien muodostamisesta.
`main.py` rakentaa Trie-rakenteen ja käynnistää komentorivikäyttöliittymän, jossa käyttäjä voi testata autocomplete-toimintoa.

---

## Ohjelman suorittaminen

Ohjelma voidaan käynnistää komentoriviltä:

```
python main.py
```

Tämän jälkeen käyttäjä voi kirjoittaa prefiksejä, joihin ohjelma palauttaa ehdotuksia. Esim. Jos syötän:

```
> th
```

ohjelma palauttaa seuraavat tulokset:

```
the
that
this
they
their
```

Ohjelman suorittaminen voidaan lopettaa kirjoittamalla

```
exit
```

---
