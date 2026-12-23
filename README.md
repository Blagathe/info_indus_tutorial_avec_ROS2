# Système 5 barres avec ROS2

Projet d'informatique industrielle d'Ilian, Agathe et Félicien : piloter un système 5 barres porte-stylo avec ROS2 sur un Raspberry Pi 5, le simuler et documenter le travail réalisé.

![Photographie du système 5 barres](doc/sphinx/source/p00_5_bars_system_pencil_holder_with_rpi_and_dynamixel/resources/img/real_system_photo.png)

**Documentation du projet : [sipapf.github.io/info_indus_tutorial_avec_ROS2](https://sipapf.github.io/info_indus_tutorial_avec_ROS2/)**

## Équipe

| Membre | Travail |
|---|---|
| Ilian | Description mécanique et électronique, modèle URDF, visualisation avec RViz |
| Agathe | Modèles géométriques et équations de pilotage, package ROS2 de contrôle, tests |
| Félicien | Code de dessin, simulation avec Gazebo, pilotage des moteurs et essais sur le système réel |

L'avancement de chaque étape est suivi sur la page d'accueil de la documentation.

## Contenu du dépôt

| Dossier | Contenu |
|---|---|
| `doc/sphinx/source/` | Sources de la documentation |
| `mujoco/five_bars_ws/` | Espace de travail ROS2 : simulation MuJoCo, modèles géométriques et tests ([mode d'emploi](mujoco/five_bars_ws/README.md)) |
| `cad/pentograph/` | Modèles 3D du système |

## Générer la documentation en local

```bash
sudo apt-get install python3-venv make
cd doc/sphinx
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
make html
firefox build/html/index.html
```

## Origine du dépôt

Ce dépôt est dérivé du cours de Manuel YGUEL, présenté ci-dessous.

### Cours d'informatique industrielle avec ROS2

Ce dépôt contient les sources d'un cours francophone présentant le développement informatique industriel avec une mise en contexte dans le cadre du développement informatique pour la robotique dans l'environnement : ROS2.

- Ce cours a été donné pour la première fois à l'INSA de Strasbourg (octobre 2024 à janvier 2025).
- Ce dépôt contient les sources du cours.
- Ce cours constitue une mise en abîme des principes qu'il présente: il est sa propre documentation, et il est disponible à l'adresse suivante: [https://yguel.github.io/informatique_industrielle_avec_ROS2/](https://yguel.github.io/informatique_industrielle_avec_ROS2/)

Il se veut être lui-même un exemple de code documenté, testé, formaté, versionné, reproductible, open-source, et collaboratif.
Si vous avez des suggestions, des corrections, des améliorations, n'hésitez pas à ouvrir une issue ou une pull request.