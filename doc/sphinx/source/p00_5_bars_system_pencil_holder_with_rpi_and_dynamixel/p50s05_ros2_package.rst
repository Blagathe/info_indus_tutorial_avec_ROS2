.. _five_bars_ros2_package:

##########################
Package ROS2 de contrôle
##########################

****************************
À quoi sert ce package ?
****************************

Le package ``five_bars_control`` permet de **commander le robot en donnant la position voulue du stylo**, au lieu des angles des moteurs.

Le robot est entraîné par deux moteurs, qui ne comprennent que des angles : :math:`q_1` pour le bras gauche et :math:`q_4` pour le bras droit.
Pour dessiner, on raisonne au contraire en positions : « placer le stylo en x = 3 cm, y = 17 cm ».
Le package fait la conversion entre les deux et refuse les positions que le robot ne peut pas atteindre.

Il s'utilise dès que l'on veut placer le stylo à une position (x, y), à la main ou depuis un programme de dessin.
Pour tester directement les moteurs, on peut envoyer des angles sans ce package (voir :ref:`five_bars_angle_test`).

Le package traite chaque position séparément : il ne contrôle pas un chemin à suivre par le stylo entre deux positions.
Pour tracer par exemple une ligne, il faut donc envoyer une suite de positions proches.

Vocabulaire
===========

.. list-table:: Notions ROS2 utilisées dans cette page
   :header-rows: 1
   :widths: 20 80

   * - Mot
     - Signification
   * - Package
     - Dossier qui regroupe le code et les fichiers d'une fonction du robot.
   * - Nœud
     - Programme ROS2 en cours d'exécution.
   * - Topic
     - Canal de communication qui porte un nom. |br|
       Des nœuds y publient des messages, d'autres les reçoivent.
   * - Message
     - Donnée envoyée sur un topic. |br|
       Son type fixe son contenu : une position, une liste de nombres, etc.
   * - Paramètre
     - Valeur de réglage donnée à un nœud à son démarrage.
   * - Fichier launch
     - Fichier qui démarre un ou plusieurs nœuds en une seule commande.
   * - Bringup
     - Mise en route du robot : démarrer ensemble tous les nœuds nécessaires. |br|
       Par habitude, un package lui est réservé : ici ``five_bars_bringup``. |br|
       Il ne contient pas de nœud, mais les fichiers launch qui démarrent |br|
       ceux des autres packages, et leurs réglages.

************************************
Où se trouve-t-il dans le projet ?
************************************

Tous les packages ROS2 du robot sont dans le dossier ``mujoco/five_bars_ws/src`` du dépôt.
Celui-ci est dans ``mujoco/five_bars_ws/src/five_bars_control`` :

.. list-table:: Fichiers du package ``five_bars_control``
   :header-rows: 1
   :widths: 48 52

   * - Fichier
     - Rôle
   * - ``src/five_bars_control_node.cpp``
     - code C++ du nœud
   * - ``src/five_bars_control_parameters.yaml``
     - liste des paramètres attendus par le nœud (nom, type, contraintes)
   * - ``launch/control.launch.py``
     - démarre le nœud et lui transmet ses paramètres
   * - ``CMakeLists.txt``
     - instructions de compilation
   * - ``package.xml``
     - nom du package et liste de ses dépendances

Un autre fichier a été ajouté hors de ce dossier : ``mujoco/five_bars_ws/src/five_bars_bringup/launch/control_sim.launch.py``.
Il démarre la simulation et le nœud de contrôle ensemble.

Sur quoi s'appuie-t-il ?
========================

Le package réutilise deux packages du projet, situés dans le même dossier ``src`` :

* ``five_bars_kinematics`` contient les modèles géométriques. Le nœud utilise le modèle inverse, qui calcule les angles à partir de la position (voir :ref:`five_bars_modelling`) ;
* ``five_bars_description`` contient le fichier ``config/geometry.yaml``, où sont écrites les longueurs des barres et les limites des moteurs.

Il utilise aussi des bibliothèques ROS2 :

* ``rclcpp`` : écrire un nœud en C++ ;
* ``geometry_msgs`` et ``std_msgs`` : types des messages ;
* ``generate_parameter_library`` : lire et vérifier les paramètres.

*****************
Point de départ
*****************

Ce qui existait déjà
====================

Avant ce package, le dossier ``mujoco/five_bars_ws/src`` contenait déjà de quoi simuler le robot :

.. list-table:: Packages existants
   :header-rows: 1
   :widths: 32 68

   * - Package
     - Rôle
   * - ``five_bars_description``
     - dimensions, limites et modèles 3D du robot
   * - ``five_bars_kinematics``
     - modèles géométriques direct et inverse
   * - ``five_bars_mujoco``
     - simulation du robot avec le logiciel MuJoCo
   * - ``five_bars_hardware``
     - liaison entre ``ros2_control`` et la simulation
   * - ``five_bars_bringup``
     - fichiers launch et réglages de ``ros2_control``

``ros2_control`` est l'ensemble d'outils ROS2 qui pilote les moteurs.
Il est réglé ici avec un contrôleur nommé ``forward_position_controller`` : il reçoit deux angles et les transmet aux moteurs.

Ce qui manquait
===============

* On ne pouvait envoyer que des **angles**. Il fallait calculer soi-même ceux qui correspondent à une position.
* Le modèle inverse existait, mais **aucun nœud ROS2 ne l'utilisait**.
* Rien ne prévenait qu'une position était impossible à atteindre.

Le package ``five_bars_control`` relie donc le modèle inverse au contrôleur existant.

.. _five_bars_angle_test:

Vérifier l'existant : envoyer des angles
========================================

Ce test a été fait avant de créer le package, pour vérifier que la simulation obéit bien aux angles demandés.
Il fonctionne sans le nœud de contrôle.

**1. Lancer la simulation.**
Dans un premier terminal, depuis la racine du dépôt :

.. code-block:: bash

   cd mujoco/five_bars_ws
   docker/start.sh ros2 launch five_bars_bringup ros2_control_sim.launch.py

Le script ``docker/start.sh`` démarre un conteneur Docker, c'est-à-dire un environnement isolé où ROS2 et la simulation sont déjà installés.
Au premier lancement, il construit cet environnement, ce qui prend plusieurs minutes.
Il compile ensuite les packages, puis exécute la commande écrite après son nom.
Une fenêtre MuJoCo affiche le robot.

**2. Ouvrir un second terminal dans le conteneur.**
Laisser le premier ouvert et, dans un nouveau terminal, depuis la racine du dépôt :

.. code-block:: bash

   cd mujoco/five_bars_ws
   docker/start.sh

Le conteneur étant déjà démarré, le script y ouvre simplement un terminal.

**3. Envoyer les angles.**
Dans ce second terminal, demander :math:`q_1 = 1{,}8` rad et :math:`q_4 = 0{,}8` rad :

.. code-block:: bash

   ros2 topic pub --once /forward_position_controller/commands std_msgs/msg/Float64MultiArray "{data: [1.8, 0.8]}"

``ros2 topic pub`` publie un message sur un topic, et ``--once`` l'envoie une seule fois.
Le robot bouge dans la fenêtre MuJoCo.

**4. Lire la position du stylo.**
Une fois le robot immobile :

.. code-block:: bash

   ros2 topic echo --once /five_bars/sim/pen_position

``ros2 topic echo`` affiche les messages reçus sur un topic.
Celui-ci est publié par la simulation, en mètres.

.. list-table:: Résultat pour les angles [1,8 ; 0,8]
   :header-rows: 1
   :widths: 50 25 25

   * - Position du stylo
     - x (m)
     - y (m)
   * - Calculée avec le modèle direct
     - 0,07988
     - 0,18139
   * - Lue dans la simulation
     - 0,07988
     - 0,18139

Les deux positions sont identiques : la simulation et le modèle géométrique sont cohérents.
Pour arrêter la simulation, appuyer sur ``Ctrl+C`` dans le premier terminal.

*************************
Comment fonctionne-t-il ?
*************************

Le package créé contient un seul nœud, nommé ``five_bars_control``.
Le tableau suit une demande, de la position voulue jusqu'au mouvement du robot.

.. list-table:: Trajet d'une demande de position
   :header-rows: 1
   :widths: 6 27 37 30

   * - N°
     - Qui agit
     - Action
     - Exemple
   * - 1
     - L'utilisateur |br|
       ou un programme
     - publie la position voulue sur le topic |br|
       ``/five_bars/pen_target``
     - x = 0,03 m |br|
       y = 0,17 m
   * - 2
     - Le nœud |br|
       ``five_bars_control``
     - calcule les angles avec le modèle inverse
     - q1 = 2,354 rad |br|
       q4 = 1,161 rad
   * - 3
     - Le nœud |br|
       ``five_bars_control``
     - vérifie que les angles respectent |br|
       les limites des moteurs
     - angles acceptés
   * - 4
     - Le nœud |br|
       ``five_bars_control``
     - publie les angles sur le topic |br|
       ``/forward_position_controller/commands``
     - ``[2.354, 1.161]``
   * - 5
     - ``ros2_control``
     - transmet les angles aux moteurs, simulés ici
     - le stylo se déplace |br|
       en (0,03 ; 0,17)

Les étapes 1 à 4 sont apportées par ce package. L'étape 5 existait déjà.

Si la position est impossible, le traitement s'arrête à l'étape 2 ou 3 : le nœud affiche un avertissement et n'envoie rien.
Le robot garde alors sa dernière consigne.

Les topics utilisés
===================

.. list-table:: Topics du nœud
   :header-rows: 1
   :widths: 40 14 46

   * - Nom du topic
     - Le nœud
     - Contenu du message
   * - ``/five_bars/pen_target``
     - le reçoit
     - position voulue du stylo, en mètres |br|
       type : ``geometry_msgs/msg/PointStamped``
   * - ``/forward_position_controller/commands``
     - le publie
     - angles ``[q1, q4]``, en radians |br|
       type : ``std_msgs/msg/Float64MultiArray``

De la commande aux moteurs
==========================

Le contrôleur ``forward_position_controller``, chargé par ``ros2_control``, reçoit les angles publiés sur ``/forward_position_controller/commands`` et garde les derniers reçus.
``ros2_control`` fonctionne en boucle, 100 fois par seconde : à chaque tour, il transmet ces angles à la liaison avec les moteurs.
En simulation, cette liaison ne les envoie à MuJoCo que s'ils ont changé.
Sans nouveau message, la dernière consigne reste donc active et le robot garde sa position.

Le traitement d'une position
============================

La fonction ``onTarget`` est appelée à chaque position reçue. Elle réalise les étapes 2 à 4 du tableau :

.. code-block:: cpp
   :caption: Fonction ``onTarget`` du nœud

   void onTarget(const PointStamped & msg)
   {
     const auto q = five_bars_kinematics::inverseKinematics(
       {msg.point.x, msg.point.y}, geometry_);
     if (!q) {
       RCLCPP_WARN(get_logger(), "Cible refusée : point inatteignable");
       return;
     }

     const auto & lim = params_.limits;
     const bool q1_ok = q->q1 >= lim.q1[0] && q->q1 <= lim.q1[1];
     const bool q4_ok = q->q4 >= lim.q4[0] && q->q4 <= lim.q4[1];
     if (!q1_ok || !q4_ok) {
       RCLCPP_WARN(
         get_logger(), "Cible refusée : hors limites (q1=%.3f, q4=%.3f)", q->q1, q->q4);
       return;
     }

     Float64MultiArray command;
     command.data = {q->q1, q->q4};
     publisher_->publish(command);
     RCLCPP_INFO(get_logger(), "Commande : q1=%.3f, q4=%.3f", q->q1, q->q4);
   }

* ``inverseKinematics`` calcule les angles. Si aucun ne convient, ``q`` est vide et la position est refusée.
* ``q1_ok`` et ``q4_ok`` indiquent si chaque angle est entre ses limites. Si l'un des deux est faux, la position est refusée.
* ``publish`` envoie les angles au contrôleur.

Comment une position est-elle vérifiée ?
========================================

Le nœud fait deux vérifications différentes, dans cet ordre.

**1. Les barres peuvent-elles atteindre ce point ?**
Cette vérification ne dépend que des dimensions du robot : longueurs des barres et décalage du stylo.
Un point peut être trop loin, même bras tendus, ou trop près, même bras repliés.
Le calcul compare donc deux distances à un minimum et à un maximum :

.. list-table:: Distances acceptées avec les dimensions actuelles
   :header-rows: 1
   :widths: 60 20 20

   * - Distance vérifiée
     - Minimum (m)
     - Maximum (m)
   * - Côté gauche : de l'axe du moteur gauche (:math:`A_1`) |br|
       au stylo
     - 0,063
     - 0,223
   * - Côté droit : de l'axe du moteur droit (:math:`A_5`) |br|
       à l'articulation des deux avant-bras (:math:`A_3`)
     - 0,068
     - 0,226

Si une seule des deux distances est hors de son intervalle, le point est **inatteignable** et aucun angle n'est calculé.
Par exemple, (0,5 ; 0,5) est à 0,707 m du moteur gauche, au-delà du maximum de 0,223 m.

Les formules sont dans la page :ref:`five_bars_modelling`, partie « Modèle géométrique inverse », sous « Conditions d'existence ».

**2. Les moteurs peuvent-ils prendre ces angles ?**
Un point accessible aux barres peut demander un angle qu'un moteur ne doit pas prendre.
Les angles calculés sont donc comparés aux limites :

* :math:`q_1` doit être entre 0,5236 et 2,9671 rad, soit de 30° à 170° ;
* :math:`q_4` doit être entre 0,1745 et 2,6180 rad, soit de 10° à 150°.

Si un angle dépasse, le point est **hors limites**.
Par exemple, (0,14 ; 0,15) est accessible aux barres, mais demande :math:`q_4` = -0,002 rad.

.. list-table:: Où sont écrites ces vérifications ?
   :header-rows: 1
   :widths: 24 76

   * - Élément
     - Emplacement, dans ``mujoco/five_bars_ws/src``
   * - Vérification 1
     - fonction ``inverseKinematics`` |br|
       ``five_bars_kinematics/src/kinematics.cpp``
   * - Vérification 2
     - fonction ``onTarget`` |br|
       ``five_bars_control/src/five_bars_control_node.cpp``
   * - Longueurs et limites
     - sections ``geometry`` et ``limits`` |br|
       ``five_bars_description/config/geometry.yaml``

.. warning::

   Le nœud ne vérifie pas les **collisions**, par exemple entre deux barres ou avec un objet.
   Il ne vérifie pas non plus le trajet entre deux positions : seule la position d'arrivée est contrôlée.

Les paramètres
==============

Le nœud a besoin des dimensions du robot et des limites des moteurs.
Le fichier ``control.launch.py`` les lit dans ``five_bars_description/config/geometry.yaml`` et les transmet au nœud à son démarrage.

.. list-table:: Paramètres du nœud
   :header-rows: 1
   :widths: 42 58

   * - Paramètre
     - Signification
   * - ``geometry.l0`` à ``geometry.l4``
     - longueurs des barres, en mètres
   * - ``geometry.pen_dx``, ``geometry.pen_dy``
     - décalage du stylo par rapport au point :math:`A_3`, en mètres |br|
       (voir l'équation :eq:`pen_offset` de la page :ref:`Modélisation <five_bars_modelling>`)
   * - ``limits.q1``, ``limits.q4``
     - angles minimal et maximal de chaque moteur, en radians

Ces valeurs ne peuvent pas être changées pendant l'exécution.

***********************
Comment l'utiliser ?
***********************

Lancer la simulation avec le nœud
=================================

Si une simulation est déjà lancée, l'arrêter avec ``Ctrl+C``.
Dans un premier terminal, depuis la racine du dépôt :

.. code-block:: bash

   cd mujoco/five_bars_ws
   docker/start.sh ros2 launch five_bars_bringup control_sim.launch.py rviz:=true

Cette commande compile les packages, puis démarre la simulation, ``ros2_control`` et le nœud de contrôle.
L'option ``rviz:=true`` ouvre aussi RViz, l'outil de visualisation de ROS2. Elle est facultative.

Vérifier que le nœud fonctionne
===============================

Dans un second terminal, depuis la racine du dépôt :

.. code-block:: bash

   cd mujoco/five_bars_ws
   docker/start.sh

Puis, dans le terminal du conteneur qui vient de s'ouvrir :

.. code-block:: bash

   ros2 topic list

``/five_bars/pen_target`` doit apparaître dans la liste.
S'il est absent, attendre quelques secondes et recommencer : ROS2 met un peu de temps à détecter les nœuds.

Envoyer une position
====================

Dans le second terminal, demander x = 0,03 m et y = 0,17 m :

.. code-block:: bash

   ros2 topic pub --once /five_bars/pen_target geometry_msgs/msg/PointStamped "{header: {frame_id: base}, point: {x: 0.03, y: 0.17}}"

* ``x`` et ``y`` sont en **mètres**. L'origine est l'axe du moteur gauche (:math:`A_1`), l'axe x est dirigé vers le moteur droit et l'axe y vers le stylo.
* ``frame_id: base`` indique que la position est donnée par rapport au bâti. Le nœud ne vérifie pas ce champ : une position donnée dans un autre repère serait mal interprétée.

Une fois le robot immobile, lire la position atteinte :

.. code-block:: bash

   ros2 topic echo --once /five_bars/sim/pen_position

Lors du test, le stylo a bien atteint la position demandée.

Comprendre la réponse
=====================

La réponse du nœud s'affiche dans le **premier** terminal :

.. list-table:: Messages du nœud
   :header-rows: 1
   :widths: 40 60

   * - Message
     - Signification
   * - ``Commande : q1=..., q4=...``
     - position acceptée, angles envoyés aux moteurs
   * - ``Cible refusée : point inatteignable``
     - les barres sont trop courtes, ou ne peuvent pas |br|
       se replier assez, pour atteindre ce point
   * - ``Cible refusée : hors limites (q1=..., q4=...)``
     - le point est à portée des barres, |br|
       mais un moteur devrait dépasser ses limites

Tests réalisés
==============

Ces positions ont été envoyées au nœud en simulation :

.. list-table:: Réponses obtenues
   :header-rows: 1
   :widths: 24 16 16 44

   * - Position (m)
     - q1 (rad)
     - q4 (rad)
     - Réponse
   * - (0,05 ; 0,18)
     - 2,093
     - 1,052
     - acceptée, position atteinte par le stylo
   * - (0,08 ; 0,19)
     - 1,695
     - 0,909
     - acceptée, position atteinte par le stylo
   * - (0,03 ; 0,17)
     - 2,354
     - 1,161
     - acceptée, position atteinte par le stylo
   * - (0,14 ; 0,15)
     - 1,359
     - -0,002
     - refusée : q4 est inférieur à sa limite de 0,1745 rad (10°)
   * - (0,5 ; 0,5)
     - aucun
     - aucun
     - refusée : point inatteignable

Autres situations
=================

* **La simulation tourne déjà sans le nœud**, lancée avec ``ros2_control_sim.launch.py`` : démarrer seulement le nœud, dans un terminal du conteneur :

  .. code-block:: bash

     ros2 launch five_bars_control control.launch.py

* **Robot réel** : le package n'a été testé qu'en simulation. La liaison entre ``ros2_control`` et les vrais moteurs reste à réaliser (voir :ref:`five_bars_real_tests`).

***********************************
Évolution : contrôle des collisions
***********************************

Cette page a été rédigée **avant** la création du test de détection de collision.

Désormais, le nœud vérifie aussi que les deux bras ne se touchent pas.
Il refuse toute position pour laquelle les axes :math:`A_2` et :math:`A_4` seraient à moins de 35 mm l'un de l'autre, affiche ``Cible refusée : collision entre les bras`` et n'envoie rien aux moteurs.

Ce contrôle et son test sont présentés dans la page :ref:`five_bars_collision_test`.
