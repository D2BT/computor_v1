# Computor V1

Projet réalisé dans le cadre du cursus de l'école 42.

Computor V1 est un programme écrit en Python permettant de résoudre des équations polynomiales de degré inférieur ou égal à 2, sans utiliser de bibliothèque mathématique externe.

## Sommaire

- Objectifs
- Installation et utilisation
- Options
- Résolution mathématique
- Discriminant
- Forme canonique
- Forme factorisée
- Racine carrée
- Fractions irréductibles
- Bonus
- Architecture du projet
- Exemples et tests
- Limitations

## 1. Objectifs

Le programme permet de :

- Parser une équation polynomiale.
- Réduire l'équation en regroupant les termes de même degré.
- Déterminer le degré du polynôme.
- Calculer le discriminant lorsque nécessaire.
- Résoudre les équations de degré 0, 1 et 2.
- Gérer les solutions réelles et complexes.
- Détecter les équations sans solution ou possédant une infinité de solutions.
- Détecter les équations de degré supérieur à 2.

Les opérations mathématiques nécessaires à la résolution sont implémentées manuellement.

## 2. Installation et utilisation

Le programme nécessite uniquement Python 3. Aucune dépendance externe n'est nécessaire.

### Utilisation classique

```bash
python3 computor.py "5 * X^0 + 4 * X^1 - 9.3 * X^2 = 1 * X^0"
```

### Syntaxe simplifiée

```bash
python3 computor.py "2X^2 - 8X + 6 = 0"
```

### Lecture depuis STDIN

Si aucune équation n'est fournie en argument, le programme attend une saisie utilisateur.

```bash
python3 computor.py
```

### Activation des bonus

```bash
python3 computor.py --bonus "2X^2 - 8X + 6 = 0"
```

Il est également possible de combiner plusieurs options.

```bash
python3 computor.py --canon --facto "2X^2 - 8X + 6 = 0"
```

## 3. Options

| Option | Description |
|---|---|
| `--bonus` | Active tous les bonus d'affichage |
| `--canon` | Affiche la forme canonique |
| `--facto` | Affiche la forme factorisée |
| `--step` | Affiche les étapes intermédiaires |
| `--frac` | Affiche les fractions irréductibles lorsque possible |
| `--help` | Affiche les options disponibles |

La gestion des erreurs et la syntaxe libre sont toujours actives.

## 4. Résolution mathématique

### 4.1. Réduction du polynôme

Un polynôme de degré n peut être représenté sous la forme :

$$P(X)=\sum_{k=0}^{n}a_kX^k$$

L'objectif de la réduction est de déplacer tous les termes dans le membre de gauche de l'équation, puis de regrouper les coefficients associés aux mêmes puissances.

Exemple :

$$5+4X+3X^2=2+X+X^2$$

$$5-2+4X-X+3X^2-X^2=0$$

$$3+3X+2X^2=0$$

Les coefficients sont stockés dans un dictionnaire Python, dans lequel chaque clé correspond à une puissance de X.

```python
{
    0: 3.0,
    1: 3.0,
    2: 2.0
}
```

Le degré du polynôme correspond à la puissance la plus élevée dont le coefficient est non nul.

### 4.2. Équation de degré 0

Forme générale :

$$c=0$$

Deux situations sont possibles :

| Condition | Solutions |
|---|---|
| c = 0 | Tous les nombres réels |
| c ≠ 0 | Aucune solution |

Exemples :

$$5=5 \Rightarrow S=\mathbb{R}$$

$$5=3 \Rightarrow S=\varnothing$$

### 4.3. Équation de degré 1

Forme générale :

$$aX+b=0$$

Avec :

$$a\neq0$$

On isole X :

$$aX=-b$$

La solution est donc :

$$\boxed{X=\frac{-b}{a}}$$

Exemple :

$$3X-6=0$$

$$X=\frac{6}{3}=2$$

### 4.4. Équation de degré 2

Forme générale :

$$aX^2+bX+c=0$$

Avec :

$$a\neq0$$

La résolution dépend de la valeur du discriminant.

## 5. Le discriminant (Delta)

Le discriminant permet de déterminer le nombre et la nature des solutions d'une équation du second degré.

Sa formule est :

$$\boxed{\Delta=b^2-4ac}$$

| Discriminant | Solutions |
|---|---|
| Δ > 0 | Deux solutions réelles distinctes |
| Δ = 0 | Une solution réelle double |
| Δ < 0 | Deux solutions complexes conjuguées |

### 5.1. Discriminant strictement positif

Lorsque :

$$\Delta>0$$

Les deux solutions réelles sont :

$$\boxed{X_1=\frac{-b+\sqrt{\Delta}}{2a}}$$

$$\boxed{X_2=\frac{-b-\sqrt{\Delta}}{2a}}$$

Exemple :

$$2X^2-8X+6=0$$

$$\Delta=(-8)^2-4\times2\times6=16$$

$$X_1=\frac{8+4}{4}=3$$

$$X_2=\frac{8-4}{4}=1$$

### 5.2. Discriminant nul

Lorsque :

$$\Delta=0$$

L'équation possède une racine réelle double :

$$\boxed{X_0=\frac{-b}{2a}}$$

Exemple :

$$X^2-4X+4=0$$

$$\Delta=16-16=0$$

$$X_0=\frac{4}{2}=2$$

### 5.3. Discriminant strictement négatif

Lorsque :

$$\Delta<0$$

L'équation ne possède aucune solution réelle, mais possède deux solutions complexes.

On utilise le nombre imaginaire i, défini par :

$$i^2=-1$$

Les solutions complexes sont :

$$\boxed{X_1=\frac{-b+i\sqrt{-\Delta}}{2a}}$$

$$\boxed{X_2=\frac{-b-i\sqrt{-\Delta}}{2a}}$$

Le programme calcule séparément la partie réelle et la valeur absolue de la partie imaginaire :

$$Re=\frac{-b}{2a}$$

$$Im=\frac{\sqrt{-\Delta}}{|2a|}$$

Les solutions affichées sont :

$$X_1=Re+iIm$$

$$X_2=Re-iIm$$

Exemple :

$$X^2+2X+5=0$$

$$\Delta=4-20=-16$$

$$X_1=-1+2i$$

$$X_2=-1-2i$$

### 5.4. Stabilité numérique

La formule classique peut provoquer une perte de précision lorsque deux nombres très proches sont soustraits.

Pour limiter ce problème, le programme utilise une méthode reposant sur les relations de Viète :

$$X_1+X_2=-\frac{b}{a}$$

$$X_1X_2=\frac{c}{a}$$

Pour un discriminant strictement positif, on calcule :

$$q=-\frac{b+\sqrt{\Delta}}{2}\quad\text{si }b\geq0$$

$$q=-\frac{b-\sqrt{\Delta}}{2}\quad\text{si }b<0$$

Les deux racines peuvent alors être obtenues avec :

$$X=\frac{q}{a}$$

$$X'=\frac{c}{q}$$

Cette méthode évite certaines soustractions entraînant une perte de précision.

## 6. Forme canonique

Option : `--canon`

La forme canonique est une autre représentation d'un polynôme du second degré.

### Formule générale

$$\boxed{P(X)=a(X-\alpha)^2+\beta}$$

Avec :

$$\boxed{\alpha=\frac{-b}{2a}}$$

$$\boxed{\beta=c-\frac{b^2}{4a}}$$

En utilisant le discriminant, on obtient également :

$$\boxed{\beta=\frac{-\Delta}{4a}}$$

### Démonstration

À partir de la forme développée :

$$P(X)=aX^2+bX+c$$

On factorise par a :

$$P(X)=a\left(X^2+\frac{b}{a}X\right)+c$$

On complète le carré :

$$P(X)=a\left[\left(X+\frac{b}{2a}\right)^2-\frac{b^2}{4a^2}\right]+c$$

On développe les termes extérieurs au carré :

$$P(X)=a\left(X+\frac{b}{2a}\right)^2+c-\frac{b^2}{4a}$$

On retrouve la forme canonique.

### Exemple

$$P(X)=2X^2-8X+6$$

$$\alpha=\frac{8}{4}=2$$

$$\beta=\frac{-16}{8}=-2$$

La forme canonique est donc :

$$\boxed{P(X)=2(X-2)^2-2}$$

### Utilité

La forme canonique permet de déterminer :

- Les coordonnées du sommet de la parabole : S(α, β).
- L'axe de symétrie : X = α.
- Le minimum du polynôme lorsque a > 0.
- Le maximum du polynôme lorsque a < 0.

La forme canonique existe pour tout polynôme du second degré, quelle que soit la valeur du discriminant.

## 7. Forme factorisée

Option : `--facto`

La forme factorisée permet d'écrire un polynôme sous la forme d'un produit de facteurs.

### 7.1. Discriminant positif

Lorsque le polynôme possède deux racines réelles distinctes :

$$\boxed{P(X)=a(X-X_1)(X-X_2)}$$

Exemple :

$$P(X)=2X^2-8X+6$$

Les racines sont :

$$X_1=3\qquad X_2=1$$

La forme factorisée est donc :

$$\boxed{P(X)=2(X-3)(X-1)}$$

### 7.2. Discriminant nul

Lorsque le polynôme possède une racine double :

$$\boxed{P(X)=a(X-X_0)^2}$$

Exemple :

$$P(X)=X^2-4X+4$$

$$X_0=2$$

$$\boxed{P(X)=(X-2)^2}$$

### 7.3. Discriminant négatif

Lorsque le discriminant est négatif, le polynôme ne possède aucune racine réelle.

Il ne peut donc pas être factorisé en facteurs du premier degré dans l'ensemble des réels.

Une factorisation dans l'ensemble des complexes reste possible, mais elle n'est pas implémentée dans ce projet.

### Utilité

La forme factorisée permet de :

- Identifier directement les racines du polynôme.
- Résoudre une équation grâce à la règle du produit nul.
- Étudier le signe du polynôme.

### Comparaison des trois formes

| Forme | Expression | Information principale |
|---|---|---|
| Développée | 2X² - 8X + 6 | Coefficients |
| Canonique | 2(X - 2)² - 2 | Sommet de la parabole |
| Factorisée | 2(X - 3)(X - 1) | Racines du polynôme |

Ces trois expressions représentent exactement le même polynôme.

## 8. Calcul de la racine carrée

Le sujet interdit l'utilisation de fonctions provenant d'une bibliothèque mathématique qui n'auraient pas été implémentées manuellement.

La racine carrée est donc calculée à l'aide de la méthode de Héron, également appelée méthode babylonienne.

### Principe

Pour calculer la racine carrée d'un nombre positif N, on utilise une approximation initiale, puis on améliore progressivement cette approximation.

La formule de récurrence est :

$$\boxed{x_{n+1}=\frac{1}{2}\left(x_n+\frac{N}{x_n}\right)}$$

### Exemple avec la racine carrée de 9

On commence avec :

$$x_0=9$$

Première approximation :

$$x_1=\frac{9+\frac{9}{9}}{2}=5$$

Deuxième approximation :

$$x_2=\frac{5+\frac{9}{5}}{2}=3.4$$

Troisième approximation :

$$x_3=\frac{3.4+\frac{9}{3.4}}{2}\approx3.023529$$

Les approximations convergent progressivement vers :

$$\sqrt{9}=3$$

### Critère d'arrêt

Le programme arrête les itérations lorsque la différence entre deux approximations successives devient suffisamment faible.

$$|x_{n+1}-x_n|\leq10^{-12}x_{n+1}$$

Cette méthode permet de calculer une racine carrée sans utiliser `math.sqrt()`.

## 9. Fractions irréductibles

Option : `--frac`

Ce bonus permet d'afficher les solutions rationnelles sous forme de fractions simplifiées.

Par exemple :

$$X=\frac{6}{8}=\frac{3}{4}$$

### 9.1. Plus grand commun diviseur (PGCD)

Pour simplifier une fraction, le programme calcule le plus grand commun diviseur du numérateur et du dénominateur.

Le PGCD est calculé avec l'algorithme d'Euclide.

$$PGCD(a,b)=PGCD(b,a\bmod b)$$

L'opération est répétée jusqu'à ce que le reste soit nul.

Exemple :

```text
PGCD(24, 18)

24 % 18 = 6
18 % 6  = 0

PGCD = 6
```

La fraction est ensuite simplifiée en divisant le numérateur et le dénominateur par leur PGCD.

$$\frac{24}{18}=\frac{24/6}{18/6}=\frac{4}{3}$$

### 9.2. Conversion des décimaux

Les coefficients décimaux sont convertis en fractions à partir de leur représentation décimale.

Exemples :

| Décimal | Fraction initiale | Fraction irréductible |
|---|---|---|
| 0.1 | 1/10 | 1/10 |
| 0.25 | 25/100 | 1/4 |
| 1.5 | 15/10 | 3/2 |
| -0.75 | -75/100 | -3/4 |

Pour diviser deux fractions, on multiplie la première par l'inverse de la seconde.

$$\frac{\frac{a}{b}}{\frac{c}{d}}=\frac{ad}{bc}$$

### 9.3. Détection des racines rationnelles

Une fraction irréductible possède une racine carrée rationnelle si son numérateur et son dénominateur sont tous les deux des carrés parfaits.

$$\sqrt{\frac{p}{q}}=\frac{\sqrt{p}}{\sqrt{q}}$$

Exemple :

$$\sqrt{\frac{9}{16}}=\frac{3}{4}$$

En revanche :

$$\sqrt{2}\notin\mathbb{Q}$$

Dans ce cas, le programme conserve l'affichage décimal de la solution.

Cette détection repose sur la représentation décimale des flottants et reste donc approximative.

### 9.4. Fractions complexes

Les parties réelle et imaginaire peuvent également être affichées sous forme fractionnaire lorsque la racine du discriminant opposé est rationnelle.

Exemple :

$$5X^2+2X+1=0$$

$$\Delta=4-20=-16$$

Les solutions sont :

$$X_1=-\frac{1}{5}+\frac{2}{5}i$$

$$X_2=-\frac{1}{5}-\frac{2}{5}i$$

## 10. Bonus implémentés

Le sujet distingue la gestion de la syntaxe libre des cinq fonctionnalités bonus supplémentaires.

### Syntaxe libre — Free form entry

Le programme accepte plusieurs représentations d'un même terme.

```text
2 * X^2
2*X^2
2X^2
```

Il accepte également les coefficients et exposants implicites.

```text
X^2  = 1 * X^2
-X   = -1 * X^1
5    = 5 * X^0
```

Les termes peuvent être désordonnés, répétés et répartis dans les deux membres de l'équation.

### Bonus 1 — Gestion des erreurs

Détection des erreurs de syntaxe et de vocabulaire :

- Caractères non autorisés.
- Équation vide.
- Signe égal absent ou multiple.
- Coefficients invalides.
- Exposants négatifs ou non entiers.
- Opérateurs consécutifs.
- Termes incomplets.
- Membres de l'équation manquants.
- Options inconnues.
- Nombre d'arguments invalide.

### Bonus 2 — Fractions irréductibles

Option : `--frac`

- Conversion des coefficients décimaux en fractions.
- Calcul du PGCD avec l'algorithme d'Euclide.
- Simplification des fractions.
- Affichage des solutions rationnelles.
- Affichage fractionnaire des solutions complexes lorsque possible.

### Bonus 3 — Étapes intermédiaires

Option : `--step`

Affichage des principales étapes de résolution :

- Identification des coefficients.
- Formule du discriminant.
- Calcul du discriminant.
- Formules de résolution.
- Résultats finaux.

### Bonus 4 — Forme canonique

Option : `--canon`

Calcul et affichage de la forme :

$$a(X-\alpha)^2+\beta$$

Ce bonus permet notamment d'identifier le sommet de la parabole.

### Bonus 5 — Forme factorisée

Option : `--facto`

Calcul et affichage de la forme :

$$a(X-X_1)(X-X_2)$$

La factorisation est effectuée dans l'ensemble des réels.

## 11. Architecture du projet

```text
ComputorV1/
├── computor.py
├── parser.py
├── maths.py
├── solve.py
├── print.py
└── README.md
```

| Fichier | Responsabilité |
|---|---|
| `computor.py` | Point d'entrée, arguments, options et gestion des exceptions |
| `parser.py` | Validation, parsing et réduction des équations |
| `maths.py` | Racine carrée, PGCD, discriminant, fractions et calcul des racines |
| `solve.py` | Résolution des équations selon leur degré |
| `print.py` | Formatage des résultats et affichage des bonus |
| `README.md` | Documentation du projet |

### Fonctionnement général

```text
Arguments / STDIN
        |
        v
Validation de l'équation
        |
        v
Parsing des termes
        |
        v
Réduction du polynôme
        |
        v
Détermination du degré
        |
        v
Résolution de l'équation
        |
        v
Affichage des solutions
        |
        v
Affichage des bonus sélectionnés
```

## 12. Exemples et tests

### Mandatory

```bash
# Degré 0 : infinité de solutions
python3 computor.py "5 = 5"

# Degré 0 : aucune solution
python3 computor.py "5 = 3"

# Degré 1
python3 computor.py "3X - 6 = 0"

# Degré 2 : discriminant positif
python3 computor.py "2X^2 - 8X + 6 = 0"

# Degré 2 : discriminant nul
python3 computor.py "X^2 - 4X + 4 = 0"

# Degré 2 : discriminant négatif
python3 computor.py "X^2 + 2X + 5 = 0"

# Degré supérieur à 2
python3 computor.py "X^3 + X = 0"

# Réduction du degré
python3 computor.py "X^3 + X = X^3"
```

### Bonus

```bash
# Forme canonique
python3 computor.py --canon "2X^2 - 8X + 6 = 0"

# Forme factorisée
python3 computor.py --facto "2X^2 - 8X + 6 = 0"

# Étapes intermédiaires
python3 computor.py --step "2X^2 - 8X + 6 = 0"

# Fraction irréductible
python3 computor.py --frac "3X - 1 = 0"

# Fractions complexes
python3 computor.py --frac "5X^2 + 2X + 1 = 0"

# Combinaison de plusieurs bonus
python3 computor.py --canon --facto --step "2X^2 - 8X + 6 = 0"

# Tous les bonus
python3 computor.py --bonus "2X^2 - 8X + 6 = 0"
```

### Gestion des erreurs

```bash
python3 computor.py ""
python3 computor.py "X++2 = 0"
python3 computor.py "X^-2 = 0"
python3 computor.py "2.5.3X = 0"
python3 computor.py "X = 0 = 1"
python3 computor.py "Y^2 + 2 = 0"
python3 computor.py --unknown "X = 0"
```

## 13. Limitations

Le programme est volontairement limité aux fonctionnalités du sujet Computor V1.

- Résolution des équations de degré inférieur ou égal à 2.
- Exposants entiers positifs ou nuls.
- Coefficients entiers ou décimaux.
- Utilisation de X comme unique variable.
- Absence de parsing des parenthèses et des expressions symboliques complexes.
- Factorisation limitée aux nombres réels.
- Précision numérique limitée par la représentation des nombres flottants.

Des tolérances relatives sont utilisées pour limiter certaines erreurs d'arrondi lors de la réduction du polynôme et du calcul du discriminant. Elles peuvent cependant assimiler une très petite différence non nulle à zéro.

Les fractions, les formes canoniques et les formes factorisées calculées à partir des flottants peuvent également présenter des approximations numériques.