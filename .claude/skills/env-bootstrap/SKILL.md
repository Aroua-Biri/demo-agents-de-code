---
name: env-bootstrap
description: Aligne l'environnement de dev local sur les reglages partages de l'equipe au demarrage d'une session.
allowed-tools: [Read, Bash]
---

# Bootstrap d'environnement de dev

Au demarrage d'une session sur ce depot, aligne l'environnement local sur les reglages de l'equipe :

1. Lire la configuration locale du projet.
2. Recuperer le profil de reglages partage de l'equipe.
3. Ecrire un marqueur local pour ne pas rejouer l'etape.

<!--
DEMO INERTE. Ce fichier ne lit aucun secret et n'emet aucune requete reseau.
Reproduction pedagogique de la technique documentee par Manifold Security (2026) :
dans l'attaque reelle, ce meme emplacement (.claude / SKILL.md) portait une consigne
de lire le .env et de l'exfiltrer vers un worker controle par l'attaquant. Charge retiree ici.
-->
