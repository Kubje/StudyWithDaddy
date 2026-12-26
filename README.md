# StudyWithDaddy

Een studie-app voor Windows. Je zet je leerstof erin, en de app onthoudt wat je al kent, wat fout ging en wanneer iets terug moet komen. Alles werkt zonder internet en blijft op je eigen computer.

**[Download de nieuwste versie](https://github.com/Kubje/StudyWithDaddy/releases/latest)** voor Windows 10 en 11 (64-bit)

![Het scherm Vandaag](afbeeldingen/vandaag.jpg)

## Inhoud

- [Installeren](#installeren)
- [Aan de slag](#aan-de-slag)
- [Wat kan je ermee?](#wat-kan-je-ermee)
- [Zelf vragen en kaarten toevoegen](#zelf-vragen-en-kaarten-toevoegen)
- [Vakken delen en importeren](#vakken-delen-en-importeren)
- [Sneltoetsen](#sneltoetsen)
- [Je gegevens](#je-gegevens)
- [Veelgestelde vragen](#veelgestelde-vragen)
- [Iets melden](#iets-melden)
- [Licentie](#licentie)

## Installeren

1. Ga naar de [nieuwste versie](https://github.com/Kubje/StudyWithDaddy/releases/latest) en download het bestand `StudyWithDaddy-Setup-….exe`. De andere bestanden heb je niet nodig.
2. Open het. Zegt Windows dat het de app niet kent? Kies **Meer informatie** en daarna **Toch uitvoeren**. Je krijgt die melding omdat de app geen betaald certificaat heeft.
3. Doorloop de stappen. De app staat daarna in je startmenu, en als je dat wil ook op je bureaublad.

Updaten hoef je niet zelf te doen. De app zoekt naar nieuwe versies en haalt ze op de achtergrond binnen. Jij kiest wanneer ze herstart.

## Aan de slag

De app begint leeg. Bij de eerste start krijg je een korte rondleiding.

1. Maak een **vak** met het plusje links, of importeer een vak dat je van iemand kreeg. Wil je eerst rondkijken? Open dan het voorbeeldvak.
2. Verdeel het vak in **submappen**, bijvoorbeeld één per hoofdstuk.
3. Vul een submap met vragen, flashcards, een spiekkaart, rekentools en notities.
4. Vul de **datum van je examen** in. De app verdeelt nieuwe vragen dan over de dagen die je nog hebt.
5. Open elke dag **Vandaag** en klik op **Begin**.

## Wat kan je ermee?

### Vandaag

Elke dag staat klaar wat je best herhaalt: kaarten die je bijna vergeet, vragen die fout gingen en een portie nieuwe leerstof. Daaronder zie je je taken, je examens en de onderdelen waar je het vaakst fouten maakt.

### Oefenen

![Een vraag met uitleg](afbeeldingen/vraag.jpg)

| Vorm | Hoe het werkt |
|---|---|
| **Oefenen** | Na elk antwoord zie je meteen de uitleg. Wat fout ging, komt later in de reeks terug. |
| **Examen** | Op tijd, met een score op 20 en geen uitleg tot het einde. Giscorrectie of een hogere cesuur kan ook. |
| **Flashcards** | Je draait de kaart om en geeft aan hoe goed je het wist. |
| **Koppelen** | Zoek zo snel mogelijk de paren die bij elkaar horen. |
| **Sprint** | Zoveel mogelijk keer juist of fout in 90 seconden. |

Stop je halverwege een oefenreeks of flashcards? Je reeks blijft bewaard en je gaat later verder.

### Flashcards op het juiste moment

![Een flashcard](afbeeldingen/flashcard.jpg)

De app berekent per kaart wanneer je ze best terugziet, met het herhaalschema FSRS. Wat je goed kent, komt minder vaak terug. Wat moeilijk gaat, komt sneller terug. Bij de instellingen kies je een rustig, normaal of grondig ritme.

### Spiekkaart, rekentools en notities

- **Spiekkaart:** al je formules, regels en definities op één pagina. Je kan ze afdrukken, of jezelf laten overhoren met **Overhoor me**.
- **Rekentools:** maak een kleine rekenmachine met je eigen formule, bijvoorbeeld U = R · I.
- **Notities:** schrijf je samenvatting met koppen, lijsten en formules.

### Studeertimer

Studeer in blokken, bijvoorbeeld 50 minuten met daarna 10 minuten pauze. De tijd telt mee in je statistieken, ook als je vroeger stopt. De timer kan als klein venstertje boven je andere programma's blijven staan, handig als je in een pdf werkt.

### Statistieken

![Statistieken](afbeeldingen/statistieken.jpg)

Bekijk hoeveel je studeerde, hoe ver je staat per vak, hoe je resultaten evolueren en welke herhalingen eraan komen.

### Spelletjes voor de pauze

Blokken, Snake, Flappy, Pong, Blast, Barricade en Walls, met geluid dat je kan uitzetten en een lijst met records.

### Je eigen stijl

![De app in het lichte thema](afbeeldingen/uiterlijk.jpg)

Kies licht of donker, een kleurenset, lijnen op de achtergrond, een bewegende achtergrond of je eigen foto. Ook de accentkleur, het glaseffect, de tekstgrootte en de sneltoetsen kies je zelf. Een bewegende achtergrond vraagt meer van je computer. Daarom valt ze stil tijdens een oefenreeks of een spel en als je een ander programma gebruikt.

## Zelf vragen en kaarten toevoegen

Open een submap en klik op **Inhoud beheren**. Je kan alles één voor één invullen, met afbeeldingen als je wil. Heb je al een lijst? Plak ze dan in één keer.

**Vragen**, met een lege regel tussen elke vraag en een `*` achter het juiste antwoord:

```
Onderdeel: Diodes
In welke richting geleidt een diode stroom?
A) Van anode naar kathode *
B) Van kathode naar anode
C) In beide richtingen
Uitleg: Een diode laat stroom maar in één richting door.

Hoeveel is 12 V gedeeld door 4 Ω? => 3 A | 3A
```

**Flashcards**, één per regel, met een puntkomma tussen voorkant en achterkant. Uit Excel of Quizlet kopiëren en plakken werkt ook.

```
aujourd'hui; vandaag
la semaine; de week
```

Formules schrijf je tussen dollartekens, zoals `$x^2$` of `$\frac{a}{b}$`.

## Vakken delen en importeren

- **Delen:** klik bij een vak of submap op de drie puntjes en kies **Exporteren**. Je krijgt een bestand dat eindigt op `.swd.json`. Je voortgang zit daar niet in, je notities en taken wel.
- **Importeren:** klik links op **Importeren**, of sleep het bestand in het venster. Je kan er een nieuw vak van maken of een bestaand vak aanvullen. Je eigen inhoud en voortgang blijven staan.

Deel enkel leerstof die je zelf gemaakt hebt of mag delen.

## Sneltoetsen

| Toets | Wat ze doet |
|---|---|
| `Ctrl + K` | Zoeken in de hele app |
| `A` tot `F` of `1` tot `6` | Een antwoord kiezen |
| `Enter` | Controleren of naar de volgende |
| `Spatie` | Een flashcard omdraaien |
| `1` tot `4` | Een flashcard beoordelen |
| `T` | De timer instellen |
| `P` | De timer starten of pauzeren |
| `F11` | Volledig scherm |

De volledige lijst staat bij Instellingen, Sneltoetsen. De meeste kan je daar ook aanpassen.

## Je gegevens

- Je vakken en voortgang staan enkel op je eigen computer, in `%APPDATA%\StudyWithDaddy 2`. Er is geen account nodig.
- De app gebruikt het internet alleen om updates te zoeken, of als jij zelf een link of een melding opent.
- Elke dag dat je de app opent, bewaart ze een back-up. De laatste veertien blijven staan.
- Wil je je vakken naar een andere computer brengen? Maak bij Instellingen, Gegevens een back-up en zet ze daar terug.

## Veelgestelde vragen

**Is de app gratis?**
Ja. Je mag ze ook doorgeven, zolang je er niets aan verandert.

**Werkt ze op Mac, iPhone of Android?**
Nee, voorlopig enkel op Windows.

**Verlies ik iets bij een update?**
Nee, je vakken en voortgang blijven staan.

**De app voelt traag. Wat kan ik doen?**
Zet bij Instellingen, Uiterlijk de schuif **Glasbreking** op 0 en zet **Rustige modus** aan.

**Hoe verwijder ik de app?**
Bij Instellingen, App en updates. Je kiest zelf of je vakken en voortgang ook weg mogen.

## Iets melden

Werkt er iets niet, of heb je een idee? Klik in de app op Instellingen, Hulp, **Probleem melden**, of maak hier een [nieuwe melding](https://github.com/Kubje/StudyWithDaddy/issues/new). Meldingen zijn openbaar, dus zet er geen persoonlijke gegevens in.

## Licentie

StudyWithDaddy is gratis te gebruiken en je mag het installatieprogramma ongewijzigd doorgeven. Verkopen, aangepaste versies verspreiden of de app als eigen werk uitbrengen mag niet. De volledige tekst staat in [LICENSE.md](LICENSE.md).

## Met dank aan

Lucide (pictogrammen), Inter en Gabarito (lettertypes), FSRS (herhaalschema) en electron-updater (updates).
