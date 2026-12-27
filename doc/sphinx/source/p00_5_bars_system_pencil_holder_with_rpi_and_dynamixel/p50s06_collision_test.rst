.. _five_bars_collision_test:

########################################
Nouveau test : détection de collision
########################################

************************
Introduction et contexte
************************

Dans le cadre du développement de tests pour ce projet et pour le code développé, le cas le plus important à traiter est la **détection de collision**.

En effet, jusqu'ici, seul le débattement angulaire des moteurs était limité. Cela n'empêche pas les bras de se toucher, notamment lorsque les axes :math:`A_2` et :math:`A_4` se rapprochent et que les barres :math:`l_2` et :math:`l_3` s'alignent presque (voir la figure ci-dessous).

C'est un cas que l'on veut **absolument éviter**. Il est critique pour deux raisons :

* il pourrait abîmer les moteurs, qui forceraient les bras l'un contre l'autre ;
* il précède une **singularité** : l'alignement de :math:`A_2`, :math:`A_3` et :math:`A_4`, barres repliées l'une sur l'autre.

C'est pourquoi cette page s'attarde sur ce cas et développe le test, ainsi que le code approprié.

.. figure:: resources/img/collision_a2_a4.png
   :align: center
   :width: 75%
   :alt: Simulation MuJoCo où les pièces montées en A2 et A4 se traversent.

   Collision entre les bras gauche (vert) et droit (bleu) dans la simulation : les pièces montées en :math:`A_2` et :math:`A_4` occupent la même place.

La simulation laisse les pièces se traverser, car les contacts n'y sont pas activés. Sur le robot réel, elles se heurteraient.

*********************
Objectif et démarche
*********************

Deux éléments sont développés :

* **le code**, dans le nœud de contrôle : il calcule la distance entre :math:`A_2` et :math:`A_4` pour la position demandée et refuse la position si cette distance est trop courte ;
* **le test**, qui vérifie que le nœud refuse les positions dangereuses et accepte les autres.

Le travail suit le développement piloté par les tests, présenté dans la page :ref:`five_bars_tests`.

.. list-table:: Étapes réalisées
   :header-rows: 1
   :widths: 8 52 40

   * - N°
     - Étape
     - Résultat
   * - 1
     - Créer une branche git à partir de ``rolling`` à jour
     - ``feat/detection-collision``
   * - 2
     - Écrire le test
     - il échoue : le contrôle n'existe pas
   * - 3
     - Ajouter la distance minimale à la configuration
     - le nœud reçoit 0,035 m
   * - 4
     - Ajouter le contrôle dans le nœud
     - les 5 tests du nœud réussissent
   * - 5
     - Essayer de mauvaises valeurs de distance
     - le test les détecte
   * - 6
     - Lancer tous les tests, puis la simulation
     - aucune régression, |br|
       position dangereuse refusée

***************************
Quand les bras se touchent
***************************

Distance de contact
===================

Sur la CAO, les pièces montées autour de :math:`A_2` et de :math:`A_4` ont un rayon de 15 mm.
Elles se touchent donc quand les deux axes sont à 15 + 15 = **30 mm**.

Ce résultat a été contrôlé en cherchant les contacts entre les modèles 3D des bras, tous les 2° dans les limites des moteurs :

* la plus grande distance :math:`A_2A_4` avec un contact est de 29,96 mm ;
* la plus petite sans contact est de 30,06 mm.

Aucune autre collision entre les bras n'a été trouvée au-dessus de 30 mm. **Surveiller la distance** :math:`A_2A_4` **suffit donc** pour ces deux bras.

Les collisions se trouvent toutes vers :math:`q_1` = 30 à 52° et :math:`q_4` = 128 à 150°, des angles autorisés pour les moteurs.

Lien avec la singularité
========================

Au moment du contact, les barres :math:`l_2` et :math:`l_3` forment encore un angle d'environ 10°.
La collision arrive donc avant l'alignement complet : l'éviter évite aussi cette singularité.

L'autre alignement possible, barres tendues de part et d'autre de :math:`A_3`, n'est pas atteignable : dans les limites des moteurs, l'angle entre :math:`l_2` et :math:`l_3` ne dépasse pas 151°.

Distance minimale retenue
=========================

La distance minimale est fixée à **35 mm** : 30 mm de contact et 5 mm de marge.

********
Le test
********

Le test est écrit dans ``five_bars_control/test/test_control_node.py``, avec les tests existants du nœud.
Il lance le vrai nœud, lui envoie des positions et observe ses réponses.

Simulation comme référence
==========================

Pour juger le nœud, le test doit connaître la vraie distance :math:`A_2A_4` sans reprendre les formules du nœud : une même erreur, présente des deux côtés, passerait inaperçue.

La **simulation MuJoCo** sert donc de référence, comme pour les modèles géométriques (voir :ref:`use_simulation_to_write_tests`).
Le test y place les bras aux angles demandés, puis lit la position des deux axes :

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_control/test/test_control_node.py
   :language: python
   :start-at: def distance_a2_a4
   :end-at: return math.dist
   :emphasize-lines: 4-5

* ``solve_closure`` place les bras et referme la chaîne en :math:`A_3`. Si c'est impossible, le test s'arrête au lieu d'utiliser une position fausse.
* ``site("A2").xpos`` est la position de :math:`A_2` calculée par MuJoCo.

Positions testées
=================

Les positions ont été choisies pour que **seule la collision** puisse expliquer un refus : elles sont atteignables et leurs angles respectent les limites des moteurs.

.. list-table:: Positions envoyées au nœud
   :header-rows: 1
   :widths: 22 13 13 16 36

   * - Position (m)
     - :math:`q_1`
     - :math:`q_4`
     - :math:`A_2A_4`
     - Réponse attendue
   * - (0,11 ; -0,080)
     - 41,8°
     - 144,7°
     - 15,9 mm
     - refusée : collision franche
   * - (0,13 ; -0,065)
     - 45,4°
     - 136,2°
     - 24,9 mm
     - refusée : collision légère
   * - (0,12 ; -0,065)
     - 49,1°
     - 132,4°
     - 32,4 mm
     - refusée : dans la marge
   * - (0,12 ; -0,060)
     - 52,5°
     - 126,4°
     - 42,4 mm
     - acceptée

La dernière position est indispensable : sans elle, un nœud qui refuserait tout réussirait le test.

Ces positions sont derrière l'axe des moteurs (y négatif). Dans la zone de dessin (x de 2 à 8 cm, y de 13 à 17 cm), :math:`A_2A_4` reste supérieur à 220 mm.

Code du test
============

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_control/test/test_control_node.py
   :language: python
   :start-at: def angles_within_limits
   :end-before: if __name__
   :dedent: 4
   :emphasize-lines: 14-16, 21

* ``angles_within_limits`` vérifie que la position est atteignable et que ses angles respectent les limites.
* ``test_target_causing_arm_collision_is_refused`` vérifie d'abord, avec la simulation, que la position est bien dangereuse. ``assert_refused`` contrôle ensuite que le nœud répond « collision » et n'envoie **aucune commande** aux moteurs.
* ``test_target_near_collision_is_accepted`` vérifie qu'une position proche, mais sans collision, est acceptée.

La distance minimale (``MIN_A2_A4``) est écrite dans le test et non lue dans la configuration du nœud. Une valeur fausse dans la configuration est ainsi détectée.

Le test utilise le package de simulation, déclaré comme dépendance de test dans ``package.xml`` :

.. code-block:: xml

   <test_depend>five_bars_mujoco</test_depend>

********************************
Le code ajouté au nœud
********************************

Distance minimale dans la configuration
=======================================

La valeur est ajoutée à ``five_bars_description/config/geometry.yaml``, avec les limites des moteurs. Elle peut ainsi être changée sans modifier le code :

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_description/config/geometry.yaml
   :language: yaml
   :start-at: limits:
   :emphasize-lines: 4

Le nœud la déclare dans ``five_bars_control/src/five_bars_control_parameters.yaml``. Elle doit être strictement positive et n'a pas de valeur par défaut : si elle manque, le nœud ne démarre pas.

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_control/src/five_bars_control_parameters.yaml
   :language: yaml
   :start-at: min_a2_a4
   :dedent: 4

Pour vérifier que le nœud reçoit la valeur, on le lance dans un terminal du conteneur, puis on lit le paramètre dans un second :

.. code-block:: console
   :emphasize-lines: 2

   root@insa-VirtualBox:/ws# ros2 param get /five_bars_control limits.min_a2_a4
   Double value is: 0.035

Contrôle de la distance
=======================

Le contrôle est placé dans la fonction ``onTarget`` de ``five_bars_control_node.cpp``, après celui des limites des moteurs et **avant l'envoi de la commande** :

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_control/src/five_bars_control_node.cpp
   :language: cpp
   :start-at: // Distance entre les axes A2 et A4
   :end-before: Float64MultiArray command;
   :dedent: 4
   :emphasize-lines: 6-10

* ``dx`` et ``dy`` sont les écarts entre :math:`A_4` et :math:`A_2`, calculés avec :math:`A_2 = (l_1\cos q_1 ;\ l_1\sin q_1)` et :math:`A_4 = (l_0 + l_4\cos q_4 ;\ l_4\sin q_4)`.
* ``std::hypot(dx, dy)`` donne la distance :math:`\sqrt{dx^2 + dy^2}`.
* Si elle est trop courte, le nœud affiche la raison et s'arrête avec ``return`` : les moteurs ne reçoivent rien.

**********************
Résultats et analyse
**********************

Les commandes de cette partie sont à lancer dans le terminal du conteneur (voir :ref:`five_bars_tests_shell`).
Les lignes importantes sont surlignées, et ``[...]`` remplace les lignes techniques retirées.

Tests du nœud
=============

.. code-block:: bash

   colcon build --packages-select five_bars_control
   source install/setup.bash
   colcon test --packages-select five_bars_control --event-handlers console_direct+

.. code-block:: text
   :emphasize-lines: 6, 8, 11
   :caption: Résultat avec la distance minimale de 35 mm

   ============================= test session starts ==============================
   platform linux -- Python 3.12.3, pytest-7.4.4, pluggy-1.4.0
   [...]
   collected 5 items

   ../../src/five_bars_control/test/test_control_node.py .....              [100%]
   [...]
   ============================== 5 passed in 4.31s ===============================
   [...]
   1/1 Test #1: test_control_node ................   Passed    6.17 sec
   100% tests passed, 0 tests failed out of 1

* ``.....`` : un point par test réussi. Un échec serait affiché par un ``F``.
* ``5 passed`` : les 3 tests existants du nœud et les 2 nouveaux réussissent.
* ``100% tests passed`` : ``colcon`` compte le fichier entier comme un seul test. Un seul échec sur les cinq afficherait donc 0 %.

Vérifier que le test sait échouer
=================================

**Question.** Le test détecte-t-il un contrôle absent ou mal réglé ?

**Modification.** Seule la valeur de ``min_a2_a4`` est changée dans ``geometry.yaml``. Après chaque changement, ``five_bars_description`` est recompilé et le test relancé.

.. list-table:: Essais avec de mauvaises valeurs
   :header-rows: 1
   :widths: 24 14 16 46

   * - Erreur simulée
     - ``min_a2_a4``
     - Résultat
     - Ce que le test détecte
   * - Contrôle désactivé
     - 0,001 m
     - 1 échec |br|
       sur 5
     - la position à 15,9 mm est acceptée
   * - Marge oubliée
     - 0,030 m
     - 1 échec |br|
       sur 5
     - les positions à 15,9 et 24,9 mm sont |br|
       refusées, mais 32,4 mm est acceptée
   * - Distance trop grande
     - 0,050 m
     - 1 échec |br|
       sur 5
     - la position à 42,4 mm est refusée à tort
   * - Aucune
     - 0,035 m
     - 5 réussites
     - rien

.. code-block:: text
   :emphasize-lines: 4, 12, 16, 18, 22
   :caption: Résultat avec le contrôle désactivé (0,001 m)

   ============================= test session starts ==============================
   collected 5 items

   ../../src/five_bars_control/test/test_control_node.py F....              [100%]

   =================================== FAILURES ===================================
   _________ TestControlNode.test_target_causing_arm_collision_is_refused _________
   [...]
                   q = self.angles_within_limits(x, y)
                   self.assertLess(distance_a2_a4(*q), MIN_A2_A4,
                                   "la cible ne provoque pas de collision")
   >               self.assert_refused(x, y, "collision")
   [...]
   /ws/src/five_bars_control/test/test_control_node.py:122: in assert_refused
       self.assertIn(reason, self.send(x, y))
   E   AssertionError: 'collision' not found in 'Commande : q1=0.730, q4=2.526'
   ----------------------------- Captured stderr call -----------------------------
   [INFO] [1798384295.508213295] [five_bars_control]: Commande : q1=0.730, q4=2.526
   [...]
   =========================== short test summary info ============================
   FAILED ../../src/five_bars_control/test/test_control_node.py::TestControlNode::test_target_causing_arm_collision_is_refused
   ========================= 1 failed, 4 passed in 1.18s ==========================

Cette sortie se lit en commençant par la dernière ligne, le bilan, puis en remontant :

* ``F....`` : le premier test a échoué ;
* ``>`` : la ligne du test qui a échoué ;
* ``E`` : la cause. Le test attendait un refus pour « collision », mais le nœud a répondu « Commande » ;
* ``Captured stderr call`` : ce que le nœud a affiché. Il a bien envoyé la commande dangereuse aux moteurs.

**Analyse.** Chaque mauvaise valeur est détectée. Les positions à 32,4 et 42,4 mm encadrent la valeur retenue : elles repèrent une distance minimale trop faible ou trop grande.

Tous les tests du projet
========================

.. code-block:: bash

   colcon build
   source install/setup.bash
   colcon test
   colcon test-result --verbose

.. code-block:: text
   :emphasize-lines: 1

   Summary: 37 tests, 0 errors, 0 failures, 0 skipped

Le projet compte maintenant **33 tests** : les 31 existants et les 2 nouveaux. ``colcon`` ajoute 4 programmes de test entiers à ce total.
Le contrôle ajouté n'a donc rien cassé dans le reste du projet.

Essai en simulation
===================

Les tests lancent le nœud seul. Cet essai vérifie toute la chaîne, jusqu'aux bras simulés.

La simulation est lancée avec le nœud (voir :ref:`five_bars_ros2_package`), puis deux positions sont envoyées depuis un second terminal du conteneur :

.. code-block:: bash

   ros2 topic pub --once /five_bars/pen_target geometry_msgs/msg/PointStamped "{header: {frame_id: base}, point: {x: 0.06, y: 0.15}}"

.. code-block:: bash

   ros2 topic pub --once /five_bars/pen_target geometry_msgs/msg/PointStamped "{header: {frame_id: base}, point: {x: 0.13, y: -0.065}}"

.. code-block:: text
   :emphasize-lines: 1-2
   :caption: Réponses du nœud, dans le terminal de la simulation

   [five_bars_control_node-8] [INFO] [1798384912.343184835] [five_bars_control]: Commande : q1=2.271, q4=0.669
   [five_bars_control_node-8] [WARN] [1798384926.545318290] [five_bars_control]: Cible refusée : collision entre les bras (A2A4=24.9 mm)

La première position est acceptée et les bras s'y déplacent. La seconde est refusée et **les bras restent immobiles**.

*************************
Limites et améliorations
*************************

* **Trajet :** seule la position d'arrivée est contrôlée, pas le mouvement entre deux positions.
* **Autres obstacles :** seuls les deux bras sont pris en compte, pas les objets posés autour du robot.
* **Robot réel :** la marge de 5 mm reste à confirmer par une mesure du jeu et de la précision des moteurs.
