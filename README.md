# DensitéPrimes

**Analyse et visualisation de la densité dans la répartition des nombres premiers**

***

## Présentation

Ce projet propose un script Python permettant de calculer et de visualiser la densité des nombres premiers dans des intervalles personnalisables. L’utilisateur indique la plage à analyser (bornes inférieure et supérieure), ainsi que la taille des sous-intervalles.  
Le script fonctionne directement sur Termux Android (et toute distribution Linux ou Windows avec Python).

L’objectif est d’illustrer, par des statistiques et un graphique, la raréfaction progressive des nombres premiers parmi les entiers et leurs fluctuations locales.

***

## Fonctionnalités

- Calcul interactif de la densité de nombres premiers par sous-intervalles personnalisés
- Visualisation graphique (courbe des densités)
- Compatible Termux Android, Linux, macOS et Windows
- Script simple et modulaire, facile à adapter

***

## Installation

### 1. Cloner le projet

```sh
git clone https://github.com/valorisa/DensitePrimes.git
cd DensitePrimes
```

### 2. Installer les dépendances

Sous Termux ou tout environnement Python :

```sh
pip install matplotlib sympy
```

Ou, sous certaines config :

```sh
pip3 install matplotlib sympy
```

***

## Utilisation

Lancer le script depuis le répertoire du projet :

```sh
python dennopre.py
```

Ou :

```sh
python3 dennopre.py
```

Le script vous demandera :
- La borne inférieure (minimum 1)
- La borne supérieure (minimum = borne inférieure)
- La taille des sous-intervalles (minimum 1)

Il affichera la densité pour chaque sous-intervalle, puis générera un graphique interactif.

***

## Exemple d’exécution

```
Calcul de la densité des nombres premiers dans une plage donnée.
Entrez la borne inférieure (entier >= 1) : 1
Entrez la borne supérieure (entier >= 1) : 1000
Entrez la taille des sous-intervalles (entier >= 1) : 100
Intervalle 1-100 : 25.00% de nombres premiers
Intervalle 101-200 : 21.00% de nombres premiers
...
Intervalle 901-1000 : 14.00% de nombres premiers
```

Un graphique illustrant la tendance sera alors affiché.

***

## Personnalisation

- Plages d’analyse : modifiez les bornes et la taille à volonté
- Visualisation : adaptez le style du graphique dans le code selon vos besoins

***

## Auteurs

- **valorisa** ([github.com/valorisa](https://www.github.com/valorisa))

***

## Licence

Projet open source, libre de modification et réutilisation (MIT ou CC0 conseillé).

***

## Notes

- Le script est optimisé pour Termux et Python ≥ 3.7
- Peut être utilisé pour explorer non seulement la densité, mais aussi les fluctuations dans la répartition des nombres premiers (idéal pour l’enseignement, la curiosité mathématique ou l’analyse avancée).
- Pour toute suggestion ou amélioration, ouvrez une “issue” sur la page GitHub du projet.

***

Si on veut ajouter des modules (export CSV, analyse avancée, etc.), n’hésitez pas à mettre la section correspondante à jour !  
Possibilité d'adapter le nom proposé **DensitéPrimes** selon l'inspiration.

***

**Bon projet et bonnes explorations mathématiques !**

Citations :
[1] IMG20250807215718.jpg https://ppl-ai-file-upload.s3.amazonaws.com/web/direct-files/attachments/images/40251661/5dfe00e1-6752-4094-a39b-557a6da6e626/IMG20250807215718.jpg
