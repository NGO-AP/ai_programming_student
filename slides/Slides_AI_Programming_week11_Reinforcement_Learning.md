---
marp: true
theme: ap-theme
paginate: true
---

<!-- _class: title-slide -->

# Reinforcement Learning
## Van explore vs exploit tot Q-learning

---

## Inhoud

- Explore vs exploit
- Multi-armed bandits en Gittins index
- Introductie reinforcement learning
- Passief vs actief leren
- Late rewards en discounting
- Q-learning: de Q-tabel en updateformule
- Demo: mountain car en taxichauffeur

---

<!-- _class: title-slide -->

# Deel 1: Explore vs Exploit

---

## Explore vs Exploit

- Wanneer kies je een restaurant dat je al kent, wanneer kies je een nieuw restaurant?
- Hoe weet je wanneer het best is om iets nieuw te proberen, of te blijven bij wat je al kent?
- Dit dilemma heet het 'explore vs exploit' dilemma

```mermaid
flowchart TD
    K[Keuze] --> E[Explore: nieuw proberen]
    K --> X[Exploit: beste keuze]
    E -.-> M[Meer informatie]
    M -.-> B[Betere keuzes later]
```

---

## Explore vs Exploit

**Explore** = het bekijken van nieuwe, ongekende opties om informatie te verkrijgen

**Exploit** = volgens je huidige kennis de beste keuze maken

Balans vinden is de kern van reinforcement learning

---

## Casino: one-armed bandits

- Een rij met one-armed bandits, elk met een vaste payout rate
- Die rates ken je niet op voorhand
- Wat is een goede strategie? Wanneer wissel je van toestel?

```
Machine 1: ?% payout    Machine 2: ?% payout    Machine 3: ?% payout
```

- Beste strategie is een combinatie van nieuwe machines proberen (explore) en de beste machine vaak gebruiken (exploit)

---

## Casino: strategie

- Houd per machine het aantal pogingen en winsten bij
- Maak een schatting van de payout rate
  - 10 keer gespeeld, 2 keer gewonnen: geschatte payout rate 20%
- Maar: verkiest u machine met 50/100 of machine met 2/5?
- Het verschil in betrouwbaarheid van de schatting is cruciaal

---

## Gittins index

- Oplossing gevonden door John Gittins in 1979
- Voor elke combinatie (pogingen, successen) een indexwaarde
- Strategie: kies telkens de bandit met de hoogste index
- Gebruikt **discounting**: een win vandaag is meer waard dan een win morgen

![](images/gittins-90.png)

Gittins index tabel voor γ = 0,90. Rijen = aantal pogingen, kolommen = aantal successen.

---

## Gittins index implementatie

We gebruiken deze benadering in Python:

```python
if n == 0:
    return float('inf')   # nooit geprobeerd, altijd exploreren
else:
    bonus = sqrt((gamma * log(t)) / (2 * n))
    return X / n + bonus
```

- `n` = aantal keren dat deze machine is geprobeerd
- `X` = aantal successen voor deze machine
- `t` = totaal aantal stappen over alle machines
- `gamma` = discount factor (bv. 0,9 of 0,99)
- Kies telkens de machine met de hoogste index

---

## Gittins index: inzicht

**0-0 is een niet-geteste bandit**

Dus zelfs als je een bandit hebt die zeker 50-50 winst geeft, dan nog is het slimmer om iets nieuw te proberen!

De index daalt naarmate je meer data hebt over een machine.

---

## Epsilon-Greedy: eenvoudig voor het labo

- Gittins index is theoretisch mooi, maar rekenintensief
- In de praktijk en in het labo gebruik je **epsilon-greedy**

```python
if np.random.rand() < epsilon:
    arm = np.random.randint(num_arms)   # explore
else:
    arm = np.argmax(estimated_rewards)  # exploit
```

- **Epsilon (ε)** bepaalt de balans: bv. ε = 0,1 betekent 10% explore, 90% exploit
- Laat ε dalen naarmate de agent meer leert (bv. ε = 1 / t)

---

## Explore vs exploit in het dagelijks leven

| Explore | Exploit |
|---------|---------|
| Studeren | 'Pluk de dag' |
| Investeren | Genieten van elke dag |
| Lange termijn doelen | Korte termijn beloningen |
| Nieuwe job proberen | Bij goede job blijven |

---

## Explore vs exploit in het dagelijks leven

- Begin van een citytrip: alles ontdekken (explore)
- Laatste dag: terug naar het beste restaurant (exploit)
- Begin van carrière: veel proberen en veranderen van job
- Naarmate je beter leert hoe de jobwereld eruitziet, ben je meer geneigd om bij een goede job te blijven

---

<!-- _class: title-slide -->

# Deel 2: Reinforcement Learning

---

## Introductie

- Tot nu toe keken we naar strategieën waar de agent de spelregels kende
- Nu kijken we naar problemen waarbij je heel weinig weet over de omgeving
- Je hebt wel toegang tot een **beloningsfunctie (reward function)**
- De agent krijgt punten (reward) of minpunten (penalty) voor zijn acties

---

## RL-framework

```mermaid
flowchart LR
    A[Agent] -->|actie| O[Omgeving]
    O -->|reward| A
    O -->|nieuwe state| A
```

- De agent opereert in een omgeving
- Krijgt een reward voor elke actie
- Leert van die feedback zonder de spelregels te kennen

---

## Toepassingen van RL

- **Robot leren stappen**: beloning als hij sneller wordt, maar niet zeggen hoe  
  `[VIDEO]` [https://www.youtube.com/watch?v=xAXvfVTgqr0](https://www.youtube.com/watch?v=xAXvfVTgqr0) — robothond die leert stappen met RL
- **Energiebeheer**: beloning bij minder energieverlies
- **Chatbots**: thumbs up/down als feedback (bijv. chatGPT)
- **Zelfrijdende wagens**: van A naar B zonder leed

---

## RL vs supervised en unsupervised learning

```mermaid
venn
    A[Supervised]
    B[Unsupervised]
    AB[Reinforcement Learning]
```

- RL bevindt zich op de kruising van supervised en unsupervised learning
- De computer heeft geen voorbeelden, maar leert uit eigen verzamelde feedback
- **Supervised**: leren van gelabelde voorbeelden
- **Unsupervised**: patronen vinden in data
- **RL**: leren van feedback uit de omgeving

---

## Passief vs actief leren

| Type | Beschrijving |
|------|-------------|
| **Passief** | Model ondergaat wat er gebeurt, stappen liggen vast |
| **Actief** | Model beslist zelf welke stappen te nemen |

- Passief: robot die video's bekijkt van vorige robots in een doolhof
- Actief: robot moet zelf beslissen welke stap interessant is

---

## Sparse vs dense rewards

- **Sparse reward**: enkel een reward bij het einddoel
  - Mountain car krijgt pas punten bij de vlag
- **Dense reward**: ook tussenliggende doelen belonen
  - Maakt leren makkelijker, sneller bijsturen

> "Dit is exact de reden waarom ik tussentijdse testen organiseer - met feedback!"

---

## Demo: Mountain Car

`[DEMO]`

- Doel: het vlaggetje boven bereiken
- De kar kent de spelregels niet: geen zwaartekracht, weet niet wat remmen en versnellen is
- Heeft veel tijd en zal veel moeten proberen
- Typisch voorbeeld van sparse reward

---

<!-- _class: title-slide -->

# Deel 3: Q-learning

---

## Late rewards maken leren moeilijker

- Sommige problemen hebben pas een beloning helemaal op het einde
  - Mountain car: enkel punten bij de vlag
  - Taxichauffeur: pas betaald op bestemming
  - Diploma: pas na jaren studie
- Hoe kan een agent dan toch onderweg iets leren?

---

## Discounted rewards

Oplossing: kijk naar **discounted rewards** in de toekomst

- Een reward nu is meer waard dan dezelfde reward later
- Net zoals bij de Gittins index gebruiken we een **discount factor (γ)**
- Typisch: γ tussen 0,9 en 0,99

```mermaid
flowchart LR
    S0[State 0] -->|actie| S1[State 1]
    S1 -->|actie| S2[State 2]
    S2 -->|actie| S3[State 3]
    S3 -->|reward| E[Eind]
    S2 -.->|γ * reward| E
    S1 -.->|γ² * reward| E
    S0 -.->|γ³ * reward| E
```

---

## De Q-tabel

- Voor elke combinatie (observatie, actie) houden we een **Q-waarde** bij
- De Q-waarde stelt de verwachte toekomstige reward voor die actie voor

| Q-tabel | Actie 1 | Actie 2 | Actie 3 | Actie 4 | Actie 5 |
|---------|---------|---------|---------|---------|---------|
| Obs 1   | 0       | 0       | 0       | 0       | 0       |
| Obs 2   | 0       | 5       | 0       | 4       | 0       |
| Obs 3   | 5       | -20     | -2      | 2       | 1       |
| Obs 4   | 0       | 0       | 0       | 0       | 0       |
| Obs 5   | 0       | 0       | 0       | 0       | 0       |

Start met neutrale verwachtingen (alles 0).

---

## Epsilon: explore vs exploit in Q-learning

In elke fase kies je met kans **epsilon (ε)**:

- **Explore** (kans ε): kies een random actie
- **Exploit** (kans 1-ε): kies de actie met de hoogste Q-waarde

Voorbeeld: bij obs 2 zou actie 2 worden gekozen (Q=5), bij obs 3 zou actie 1 worden gekozen (Q=5).

---

## Q-update formule

Na elke actie werken we de Q-tabel bij:

$$Q(s,a) \leftarrow Q(s,a) + \alpha \cdot (r + \gamma \cdot \max_{a'} Q(s',a') - Q(s,a))$$

| Symbool | Betekenis |
|---------|-----------|
| α | Learning rate (hoe snel leren) |
| γ | Discount factor (toekomst vs nu) |
| r | Ontvangen reward |
| s' | Nieuwe state na de actie |

---

## Voorbeeld: taxichauffeur

`[LIVE DEMO]`

- De taxi moet een passagier oppikken en afzetten op de juiste plaats
- Penalties:
  - Elke move kost -1
  - Fout afzetten van passagier kost zeer veel
  - Juist afzetten geeft beloning
- De Q-tabel is hier rechtstreeks bruikbaar (discrete states)

---

## Discretisatie

Voor continue observaties (bv. Mountain Car) moeten we **discretiseren**:

```python
def discretize_observation(observation, bins, obs_space):
    normalized = (observation - obs_space.low) / (obs_space.high - obs_space.low)
    discretized = np.floor(normalized * bins).astype(int)
    return np.clip(discretized, 0, bins - 1)
```

Voorbeeld: positie en snelheid van Mountain Car naar 10x10 bins = 100 mogelijke states

---

## Q-learning in de praktijk

- Notebooks: `RL_voorbeelden` en `taxi_notebook`
- Bouw je eigen Q-tabel voor een eenvoudige omgeving
- Experimenteer met verschillende hyperparameters:
  - Learning rate (α)
  - Discount factor (γ)
  - Epsilon (ε)

---

## Samenvatting

- **Explore vs exploit**: de fundamentele tradeoff in RL
- **Epsilon-Greedy** en **Gittins index**: strategieën om de balans te vinden
- **Reinforcement learning**: agent leert uit eigen feedback in een onbekende omgeving
- **Q-learning**: houd een Q-tabel bij met verwachte rewards per (state, actie)
- **Discounting**: toekomstige rewards zijn minder waard
- **Demo's**: Mountain Car en taxichauffeur

---

<!-- _class: title-slide -->

# Vragen?