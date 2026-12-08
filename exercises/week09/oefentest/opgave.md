# Voorbeeldtest AI Programming

## Oefening 1: Het Luciferspel (Minimax, Alpha-Beta & Expectimax)

### Het probleem
Op tafel liggen $N$ lucifers (standaard $N = 10$). Twee spelers (AI `'X'` en tegenstander `'O'`) nemen om beurten **1, 2 of 3** lucifers weg (je mag natuurlijk nooit meer lucifers nemen dan er nog liggen). **Wie de laatste lucifer pakt, verliest het spel.**

### Opdracht
1. **Spelmechanica & Minimax met Alpha-Beta Pruning:**
   * Schrijf `minimax(matches, is_maximizing, alpha, beta)` die de beste score bepaalt vanuit het standpunt van de AI (`+1` als de AI wint, `-1` als de tegenstander wint).
   * Schrijf `best_move(matches)` die teruggeeft hoeveel lucifers (1, 2 of 3) de AI best pakt.
2. **Expectimax-variant:**
   * Stel dat de tegenstander niet optimaal speelt, maar telkens **willekeurig** 1, 2 of 3 lucifers pakt (met gelijke kans voor elke geldige zet).
   * Schrijf `expectimax(matches, is_maximizing)` waarbij de beurt van de tegenstander een **chance-node** wordt in plaats van een min-node.
   * Schrijf `best_move_expectimax(matches)` en vergelijk het resultaat met deel 1 voor $N = 9$ (een verliezende positie tegen een perfecte speler).

### Puntenverdeling (20p)
* Correcte terminale check & geldige zetten: 4p
* Werkende Minimax met Alpha-Beta pruning: 6p
* Werkende Expectimax (chance-node): 6p
* `best_move`-functies en korte vergelijking bij $N = 9$: 4p

---

## Oefening 2: Het Dieetprobleem (OSQP – Lineair Programmeren)

### Het probleem
Een sporter wil zijn dagelijkse maaltijd samenstellen uit twee voedingsmiddelen: **Havermout ($H$)** en **Kwark ($K$)**. Hij wil de **totale kostprijs minimaliseren**, maar moet wel aan een aantal voedingswaarden voldoen:

* **Havermout ($H$):** kost €0,30 per portie, bevat 5g eiwit en 20g koolhydraten.
* **Kwark ($K$):** kost €0,80 per portie, bevat 15g eiwit en 5g koolhydraten.

### Beperkingen
* Hij heeft **minstens** 45g eiwit nodig.
* Hij heeft **minstens** 60g koolhydraten nodig.
* Hij wil **maximaal** 10 porties in totaal eten ($H + K \le 10$).
* Het aantal porties kan niet negatief zijn ($H, K \ge 0$).

*(Let op: in tegenstelling tot de fabrieksoefening heb je hier zowel $\ge$ als $\le$ beperkingen, en moet je de kostprijs **minimaliseren** in plaats van winst maximaliseren.)*

### Opdracht
1. Stel de matrices $P$, $q$, $A$, $l$ en $u$ op en los het probleem op met OSQP.
2. Print hoeveel porties havermout en kwark optimaal zijn, en wat de totale kostprijs is.
3. Giet je oplossing in een wrapperfunctie `optimize_diet(price_h, price_k, min_protein, min_carbs, max_portions)` zodat je de parameters makkelijk kunt aanpassen. Vang ook het geval op waarin het probleem onoplosbaar (`infeasible`) is.

### Puntenverdeling (20p)
* Goede kostfunctie ($P$ en $q$): 3p
* Goede constraints ($A$, $l$ en $u$ met juiste onder- en bovengrenzen): 6p
* Werkende code met juiste oplossing & kostprijs: 5p
* Wrapperfunctie met variabele parameters en `infeasible`-check: 6p