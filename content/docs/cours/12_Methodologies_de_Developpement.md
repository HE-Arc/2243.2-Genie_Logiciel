---
title: "12 - Méthodologies de développement"
type: docs
weight: 20
---
# Chapitre 12 : Méthodologies de développement

## Slides : partie 1

{{<slides "https://he-arc.github.io/2243.2-Genie_Logiciel-SLIDES/12_Methodologies_de_developpement_partie1.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/2243.2-Genie_Logiciel-SLIDES/12_Methodologies_de_developpement_partie1.html?print-pdf)

## Slides : partie 2

{{<slides "https://he-arc.github.io/2243.2-Genie_Logiciel-SLIDES/12_Methodologies_de_developpement_partie2.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/2243.2-Genie_Logiciel-SLIDES/12_Methodologies_de_developpement_partie2.html?print-pdf)

## Méthodologies de développement

### Waterfall (cascade)
{{< figure src="/images/methode_cascade_sequence.svg#center" width="100%">}}

Phases et retours depuis la maintenance : chaque retour redescend toute la cascade à partir de la phase touchée.

### Modèle en V
{{< figure src="/images/methode_en_v_sequence.svg#center" width="100%">}}

Chaque phase de conception prépare ses tests. Différence avec la cascade : les tests sont préparés pendant la descente, et chaque échec renvoie à la phase qui a écrit le test.

### Scrum
{{< figure src="/images/scrum_processus.svg#center" width="60%">}}

Inspiré de : [https://www.intersim.ch](https://www.intersim.ch)

## Développement Agentique

{{< figure src="/images/methode_agentique_sequence.svg#center" width="100%">}}

Une fonctionnalité à la fois, l'humain valide chaque étape. Différence avec le V : chaque phase est tenue par un agent, et l'humain ne code plus, il vérifie et valide.
