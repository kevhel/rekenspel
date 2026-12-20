# Rekenspel

Een interactief Nederlandstalig rekenspel met splitsoefeningen en plus/min-sommen.

## Installeren en starten

### Klassieke installatie

Vereist Python 3.14 of hoger en [uv](https://docs.astral.sh/uv/). Clone de repository en installeer de vastgelegde dependencies:

```bash
git clone https://github.com/kevhel/rekenspel.git
cd rekenspel
uv sync --frozen
uv run rekenspel
```

Kies in het spel het hoogste getal, het aantal oefeningen en het speltype. Je kunt tijdens het beantwoorden `stop` typen om eerder af te sluiten.

### Windows-installer

Download de Windows `.exe`-installer van de [nieuwste release](https://github.com/kevhel/rekenspel/releases/latest), voer hem uit en start **Rekenspel** via het Startmenu.

### Linux AppImage

Download de `.AppImage` van de [nieuwste release](https://github.com/kevhel/rekenspel/releases/latest), maak hem uitvoerbaar en start hem in een terminal:

```bash
chmod +x Rekenspel-*.AppImage
./Rekenspel-*.AppImage
```

### macOS-installer

Download en open het `.pkg`-bestand van de [nieuwste release](https://github.com/kevhel/rekenspel/releases/latest). Na installatie start je het spel in Terminal:

```bash
rekenspel
```

## Docker

Met Docker hoef je Python of de projectdependencies niet lokaal te installeren. Bouw de image vanuit de repository en start de interactieve container:

```bash
git clone https://github.com/kevhel/rekenspel.git
cd rekenspel
docker build -t rekenspel .
docker run --rm -it rekenspel
```

De `-it` opties zijn nodig om in de terminal met het spel te kunnen werken.
