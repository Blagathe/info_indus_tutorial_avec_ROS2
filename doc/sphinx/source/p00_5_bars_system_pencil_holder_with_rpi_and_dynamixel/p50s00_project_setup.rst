.. _five_bars_setup:

###################
Démarrage du projet
###################

Cette page récapitule la mise en place du projet, pour pouvoir la refaire facilement et sans rien oublier.
Elle résume les chapitres du cours et y renvoie pour les explications détaillées et les captures d'écran.

Toutes les commandes sont données pour **Ubuntu**, seul système utilisé dans cette page.

**************
Vue d'ensemble
**************

Le démarrage comporte deux parties :

* **l'installation de l'équipe**, faite une seule fois, par une seule personne ;
* **l'installation individuelle**, refaite par chaque membre sur son poste de travail.

.. list-table:: Étapes de démarrage
   :header-rows: 1
   :widths: 24 38 38

   * - Partie
     - Étape
     - Résultat attendu
   * - Équipe
     - :ref:`1. Créer l'organisation GitHub <setup_team_org>`
     - Un compte commun au groupe
   * - Équipe
     - :ref:`2. Copier le dépôt du cours <setup_team_copy>`
     - Dépôt principal de l'équipe
   * - Équipe
     - :ref:`3. Régler le dépôt principal <setup_team_settings>`
     - Pull requests et publication autorisées
   * - Équipe
     - :ref:`4. Publier la documentation <setup_team_publish>`
     - Site de l'équipe en ligne
   * - Poste de travail
     - :ref:`1. Installer les outils <setup_computer>`
     - Git et VS Code prêts
   * - Poste de travail
     - :ref:`2. Relier le poste à GitHub <setup_ssh>`
     - Clé SSH reconnue
   * - Poste de travail
     - :ref:`3. Récupérer le projet <setup_fork>`
     - Fork personnel cloné
   * - Poste de travail
     - :ref:`4. Générer la documentation <setup_doc>`
     - Site visible en local
   * - Poste de travail
     - :ref:`5. Installer Docker <setup_docker>`
     - Docker utilisable sans ``sudo``
   * - Poste de travail
     - :ref:`6. Lancer la simulation du 5 barres <setup_sim>`
     - Robot visible et tests lancés

Noms à remplacer
================

Les commandes contiennent des noms à adapter :

.. list-table::
   :header-rows: 1
   :widths: 24 38 38

   * - Dans les commandes
     - Signification
     - Dans notre projet
   * - ``mon_login``
     - compte GitHub personnel
     - ``Blagathe``, ``Schindelux`` ou ``Feliplem``
   * - ``mon_groupe``
     - organisation GitHub de l'équipe
     - ``SiPaPf``
   * - ``mon_depot``
     - nom du dépôt sur GitHub
     - ``info_indus_tutorial_avec_ROS2``

Sur l'ordinateur, le projet est toujours dans ``~/info_indus/info_indus_tutorial``.

************************
Installation de l'équipe
************************

**Une seule personne** copie le dépôt git du cours : tout le projet se base sur cette copie.
Elle contient les pages de documentation à compléter, les modèles 3D du robot et l'espace de travail ROS2 de la simulation.

Cette partie se fait entièrement sur le site de GitHub, avec un compte personnel.

.. _setup_team_org:

Étape 1 : créer l'organisation GitHub
=====================================

**Cours :** :doc:`Coopérer grâce aux pull requests </c01_create_and_publish_doc/p01s06_cooperate_by_pull_request>`

Le dépôt principal appartient à une **organisation**, et non à l'un des membres.

#. Cliquer sur sa photo de profil → ``Your organizations`` → ``New organization``, puis choisir ``Free``.
#. Donner le nom du groupe, sans espace ni accent.
#. Inviter les autres membres avec leur login GitHub.

.. _setup_team_copy:

Étape 2 : copier le dépôt du cours
==================================

#. Ouvrir le `dépôt du cours <https://github.com/yguel/informatique_industrielle_avec_ROS2>`_ et cliquer sur ``Fork``.
#. Choisir l'organisation comme ``Owner`` et saisir le nom du dépôt.
#. **Décocher** ``Copy the rolling branch only``, pour copier aussi la branche ``gh-pages``, qui contient le site.
#. Cliquer sur ``Create fork``.

La copie obtenue est le **dépôt principal** de l'équipe. Sa branche de référence est ``rolling``.

.. _setup_team_settings:

Étape 3 : régler le dépôt principal
===================================

**Cours :** :doc:`Coopérer grâce aux pull requests </c01_create_and_publish_doc/p01s06_cooperate_by_pull_request>`, :ref:`réglages des actions <setup_git_actions>`

Un fork ne reprend pas les réglages du dépôt d'origine. Dans l'onglet ``Settings`` du dépôt principal :

* ``General`` : cocher ``Issues``, ``Allow merge commits``, ``Allow squash merging`` et ``Automatically delete head branches`` ;
* ``Actions`` → ``General`` : cocher ``Allow all actions and reusable workflows``, ``Read and write permissions`` et ``Allow GitHub Actions to create and approve pull requests`` ;
* ``Pages`` : publier depuis la branche ``gh-pages``.

Ouvrir ensuite l'onglet ``Actions`` et activer les workflows si GitHub le demande.

.. _setup_team_publish:

Étape 4 : publier la documentation
==================================

**Cours :** :doc:`Publier la documentation </c01_create_and_publish_doc/p01s05_www_doc>`

À chaque changement de ``rolling``, GitHub génère le site et le range dans la branche ``gh-pages``.
Le fichier qui commande cette publication désigne encore le dépôt du cours. Il faut le corriger :

#. Sur la page du dépôt principal, ouvrir ``.github/workflows/documentation.yml`` et cliquer sur le crayon.
#. Remplacer l'adresse de la ligne ``git clone`` par celle du dépôt principal :

   .. code-block:: text

      git clone https://github.com/mon_groupe/mon_depot.git --branch gh-pages --single-branch gh-pages

#. Cliquer sur ``Commit changes``, choisir ``Create a new branch`` et ouvrir la pull request. Vérifier qu'elle va vers ``mon_groupe`` / ``rolling``, et non vers le dépôt du cours.
#. Fusionner la pull request.
#. Dans l'onglet ``Actions``, vérifier que la publication réussit.

Le site est ensuite visible à l'adresse ``https://mon_groupe.github.io/mon_depot/``.
Il reste à envoyer l'adresse du dépôt principal aux autres membres.

*********************************************
Installation individuelle du poste de travail
*********************************************

**Chaque membre** suit cette partie sur son propre ordinateur, y compris la personne qui a préparé le dépôt principal.

.. _setup_computer:

Étape 1 : installer les outils
==============================

**Cours :** :doc:`Création du projet </c01_create_and_publish_doc/p01s02_create_and_publish_doc>`, :doc:`Première documentation Sphinx </c01_create_and_publish_doc/p01s04_create_doc>`

.. important::

   Utiliser **Ubuntu 22.04 ou 24.04**. Pour une nouvelle installation, choisir la 24.04, version utilisée par le cours.
   ROS2 n'est pas à installer sur le poste : il est fourni par Docker (étape 5).

**1. Installer les outils** de git et de la documentation :

.. code-block:: bash

   sudo apt-get update
   sudo apt-get install git make python3-venv

**2. Installer VS Code**, s'il est absent :

.. code-block:: bash

   sudo snap install --classic code

**3. Installer les extensions** conseillées par le cours :

.. code-block:: bash

   for extension in \
     nhoizey.gremlins mhutchie.git-graph \
     ms-python.python ms-python.debugpy swyddfa.esbonio \
     ms-vscode.cpptools ms-vscode.cmake-tools coolchyni.beyond-debug \
     krosf.vscode-valgrind hediet.debug-visualizer AloyseTech.hex-array-formatter \
     zachflower.uncrustify nonanonno.vscode-ros2 \
     jaehyunshim.vscode-ros2 althack.ament-task-provider
   do
     code --install-extension "$extension"
   done

**4. Régler les raccourcis clavier.**
Ouvrir ``~/.config/Code/User/keybindings.json`` et y copier le contenu suivant.
Il empêche notamment ``Ctrl+Q`` de fermer VS Code par erreur.

.. literalinclude:: ../c01_create_and_publish_doc/resources/code/config.vscode/keybindings.json
   :language: json

Ce fichier est propre à chaque ordinateur. Les autres réglages de VS Code sont déjà dans le dépôt, dans ``.vscode/settings.json``.

.. _setup_ssh:

Étape 2 : relier le poste à GitHub
==================================

**Cours :** :doc:`Publier la documentation </c01_create_and_publish_doc/p01s05_www_doc>`

La clé SSH permet d'envoyer son travail sur GitHub sans mot de passe.

**1. Créer un compte** sur `github.com <https://github.com/signup>`_, si besoin.

**2. Créer la clé**, avec sa propre adresse e-mail :

.. code-block:: bash

   ssh-keygen -t ed25519 -C "mon.email@exemple.fr" -f ~/.ssh/id_ed25519_info_indus_tutorial

**3. Afficher la partie publique** et la copier :

.. code-block:: bash

   cat ~/.ssh/id_ed25519_info_indus_tutorial.pub

**4. L'ajouter à GitHub :** photo de profil → ``Settings`` → ``SSH and GPG keys`` → ``New SSH key``.

**5. Charger la clé**, puis vérifier la connexion :

.. code-block:: bash

   ssh-agent /bin/bash

.. code-block:: bash

   ssh-add ~/.ssh/id_ed25519_info_indus_tutorial
   ssh -T git@github.com

GitHub doit répondre par un message contenant le login.

.. note::

   ``ssh-agent /bin/bash`` ne vaut que pour le terminal où il est lancé.
   Si un ``git push`` est refusé avec ``Permission denied (publickey)`` dans un nouveau terminal, relancer les commandes ``ssh-agent`` et ``ssh-add``.

.. _setup_fork:

Étape 3 : récupérer le projet
=============================

**Cours :** :doc:`Coopérer grâce aux pull requests </c01_create_and_publish_doc/p01s06_cooperate_by_pull_request>`

Chacun travaille dans son **fork**, sa copie personnelle du dépôt principal.

**1. Créer son fork.**
Sur la page du dépôt principal, cliquer sur ``Fork``, garder son compte personnel comme ``Owner`` et **décocher** ``Copy the rolling branch only``.

**2. Cloner son fork** et ajouter l'adresse du dépôt principal :

.. code-block:: bash

   mkdir -p ~/info_indus
   cd ~/info_indus
   git clone git@github.com:mon_login/mon_depot.git info_indus_tutorial
   cd info_indus_tutorial
   git remote add upstream https://github.com/mon_groupe/mon_depot.git

**3. Indiquer son identité**, qui apparaîtra dans les commits :

.. code-block:: bash

   git config user.email "mon.email@exemple.fr"
   git config user.name "Prénom NOM"

**4. Vérifier les adresses :**

.. code-block:: bash

   git remote -v

* ``origin`` doit désigner son propre fork, où l'on envoie son travail ;
* ``upstream`` doit désigner le dépôt principal, d'où l'on récupère le travail des autres.

.. _setup_doc:

Étape 4 : générer la documentation
==================================

**Cours :** :doc:`Première documentation Sphinx </c01_create_and_publish_doc/p01s04_create_doc>`

Cette étape permet de voir le site sur son ordinateur avant d'envoyer une modification.

**1. Installer Sphinx**, une seule fois, dans un environnement Python propre au projet :

.. code-block:: bash

   cd ~/info_indus/info_indus_tutorial/doc/sphinx
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

**2. Générer et ouvrir le site**, après chaque modification :

.. code-block:: bash

   cd ~/info_indus/info_indus_tutorial/doc/sphinx
   source .venv/bin/activate
   make html
   firefox build/html/index.html

.. _setup_docker:

Étape 5 : installer Docker
==========================

**Cours :** :ref:`Installer l'environnement <five_bars_installation>`

Docker exécute la simulation dans un **conteneur**, un environnement isolé où ROS2 Jazzy et MuJoCo sont déjà installés.
Tous les postes utilisent ainsi les mêmes versions, sous Ubuntu 22.04 comme sous Ubuntu 24.04.

**1. Ajouter le dépôt de paquets de Docker :**

.. code-block:: bash

   sudo apt-get update
   sudo apt-get install ca-certificates curl
   sudo install -m 0755 -d /etc/apt/keyrings
   sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
   sudo chmod a+r /etc/apt/keyrings/docker.asc
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo $VERSION_CODENAME) stable" | sudo tee /etc/apt/sources.list.d/docker.list
   sudo apt-get update

**2. Installer Docker :**

.. code-block:: bash

   sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

**3. Autoriser son compte à utiliser Docker** sans ``sudo`` :

.. code-block:: bash

   sudo usermod -aG docker $USER

Fermer puis rouvrir la session Ubuntu pour que ce changement soit pris en compte.

**4. Vérifier l'installation :**

.. code-block:: bash

   docker run --rm hello-world

Le message ``Hello from Docker!`` doit s'afficher.

.. _setup_sim:

Étape 6 : lancer la simulation du 5 barres
==========================================

**Cours :** :ref:`Aide-mémoire du 5 barres <cheatsheet_five_bars>`

**1. Lancer la simulation :**

.. code-block:: bash

   cd ~/info_indus/info_indus_tutorial/mujoco/five_bars_ws
   docker/start.sh ros2 run five_bars_mujoco direct_gui

Au premier lancement, le script construit l'image Docker du projet, ce qui prend une dizaine de minutes.
Les lancements suivants sont rapides.
Le robot doit s'afficher et suivre les deux curseurs ``q1`` et ``q4``.

**2. Fermer la simulation, puis lancer les tests :**

.. code-block:: bash

   docker/start.sh test

Avec la version actuelle du projet, tous les tests doivent réussir (voir :ref:`five_bars_tests`).
Avec une nouvelle copie du cours, ceux des modèles géométriques échouent : c'est normal, leur code reste à écrire.

**3. Ouvrir un terminal dans le conteneur**, pour utiliser les commandes ROS2 :

.. code-block:: bash

   docker/start.sh

Taper ``exit`` pour en sortir. Le code est modifié sur l'ordinateur, dans ``mujoco/five_bars_ws/src``, et compilé dans le conteneur.

*******************
Vérification finale
*******************

Le démarrage est terminé quand chaque ligne est vraie.

**Pour l'équipe**

* Le dépôt principal contient les branches ``rolling`` et ``gh-pages``.
* Dans ``documentation.yml``, la ligne ``git clone`` désigne le dépôt principal.
* L'onglet ``Actions`` affiche une publication réussie, et le site est en ligne.

**Sur chaque poste**

* ``git remote -v`` affiche son fork pour ``origin`` et le dépôt principal pour ``upstream``.
* ``git config user.name`` et ``git config user.email`` affichent sa propre identité.
* ``make html`` génère la documentation sans erreur.
* ``docker run --rm hello-world`` fonctionne sans ``sudo``.
* La simulation du 5 barres s'ouvre et les tests se lancent.

Erreurs fréquentes
==================

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Constat
     - Solution
   * - ``upstream`` contient encore ``mon_groupe``, le nom d'exemple du cours
     - ``git remote set-url upstream`` suivi de la vraie adresse du dépôt principal
   * - Le site en ligne ne change pas
     - vérifier les réglages ``Pages`` et ``Actions``, puis la ligne ``git clone`` de ``documentation.yml``
   * - Un nouveau fichier de ``.github/`` n'apparaît pas dans ``git status``
     - le ``.gitignore`` du projet exclut ce dossier : l'ajouter avec ``git add -f``
   * - ``make html`` ne trouve pas une extension
     - activer l'environnement avec ``source .venv/bin/activate``, dans ``doc/sphinx``
   * - ``docker`` affiche ``permission denied``
     - fermer et rouvrir la session après la commande ``usermod``

********************************
Méthode de travail pour la suite
********************************

Chaque nouvelle modification suit le même cycle, toujours à partir de ``rolling`` à jour :

.. code-block:: bash

   # Aller dans le dossier du projet
   cd ~/info_indus/info_indus_tutorial

   # Se placer sur la branche principale, rolling
   git switch rolling

   # Récupérer les nouveautés de la branche rolling du dépôt principal (upstream)
   # --ff-only : avancer seulement si rolling n'a pas de commit local en plus ;
   #             sinon, git s'arrête sans rien modifier
   git pull --ff-only upstream rolling

   # Créer une nouvelle branche à partir de rolling et s'y placer
   # -c (create) : créer la branche ; sans -c, git va sur une branche existante
   git switch -c docs/ma-modification

   # Modifier les fichiers, puis choisir ceux à mettre dans le commit
   git add chemin/du/fichier

   # Enregistrer les changements dans l'historique local
   # -m (message) : donner le message du commit dans la commande
   git commit -m "docs(page): décrire la modification"

   # Envoyer la branche sur son fork (origin)
   # -u (set-upstream) : relier la branche locale à celle du fork ;
   #                     ensuite, « git push » suffit pour cette branche
   git push -u origin docs/ma-modification

Ouvrir ensuite une pull request avec le bouton ``Compare & pull request`` de son fork.
Vérifier qu'elle va bien vers ``mon_groupe`` / ``rolling``, et non vers le dépôt du cours.

Une fois la pull request fusionnée, mettre à jour son ordinateur et son fork :

.. code-block:: bash

   git switch rolling
   git pull --ff-only upstream rolling
   git push origin rolling

* **Ne jamais** faire de commit directement sur ``rolling``.
* **Éviter** ``git add .`` : ajouter les fichiers un par un.
* **Un commit** correspond à un seul changement, avec un type au début du message : ``feat``, ``fix``, ``docs``, ``test``, ``ci``, etc.

Ces règles sont détaillées dans les chapitres :doc:`Versionning avec git </c01_create_and_publish_doc/p01s03_git>` et :doc:`Coopérer grâce aux pull requests </c01_create_and_publish_doc/p01s06_cooperate_by_pull_request>`.
