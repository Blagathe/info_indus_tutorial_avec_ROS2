.. _mechanical_description:
.. _five_bars_modelling:

#######################################
Modélisation et équations de pilotage
#######################################

************************************
Schéma cinématique et paramétrage
************************************

.. figure:: resources/img/schema_cinematique.svg
   :align: center
   :alt: Schéma cinématique du système 5 barres avec les points A1 à A5, les longueurs l0 à l4 et les angles q1 à q4

   Schéma cinématique et paramétrage du système 5 barres

Le repère fixe :math:`R_0(A_1, \vec{x}_0, \vec{y}_0)` est lié au bâti.
Chaque barre porte un repère :math:`R_i(\vec{x}_i, \vec{y}_i)`, obtenu par une rotation autour de l'axe :math:`\vec{z}_0`, commun à tous les repères.
Sur le schéma, les quatre angles sont mesurés à partir de :math:`\vec{x}_0`.

.. list-table:: Angles et repères
   :header-rows: 1
   :widths: 20 40 40

   * - Angle
     - Rotation
     - Direction de :math:`\vec{x}_i`
   * - :math:`q_1`
     - :math:`R_1` par rapport à :math:`R_0`
     - de :math:`A_1` vers :math:`A_2`
   * - :math:`q_2`
     - :math:`R_2` par rapport à :math:`R_0`
     - de :math:`A_2` vers :math:`A_3`
   * - :math:`q_3`
     - :math:`R_3` par rapport à :math:`R_0`
     - de :math:`A_3` vers :math:`A_4`
   * - :math:`q_4`
     - :math:`R_4` par rapport à :math:`R_0`
     - de :math:`A_5` vers :math:`A_4`

Les angles :math:`q_1` et :math:`q_4` sont imposés par les moteurs.
Les angles :math:`q_2` et :math:`q_3` sont passifs : ils résultent de la fermeture de la chaîne.

Le changement de repère de :math:`R_i` vers :math:`R_0` s'écrit :

.. math::

   \vec{x}_i = \cos q_i\,\vec{x}_0 + \sin q_i\,\vec{y}_0
   \qquad
   \vec{y}_i = -\sin q_i\,\vec{x}_0 + \cos q_i\,\vec{y}_0

***********
Géométrie
***********

.. list-table:: Dimensions du système 5 barres
   :header-rows: 1
   :widths: 20 40 40

   * - Paramètre
     - Définition
     - Schéma, valeurs vérifiées dans la CAO (mm)
   * - :math:`l_0`
     - :math:`A_1A_5`, bâti
     - 137,98
   * - :math:`l_1`
     - :math:`A_1A_2`, bras gauche
     - 80
   * - :math:`l_2`
     - :math:`A_2A_3`, avant-bras gauche
     - 157
   * - :math:`l_3`
     - :math:`A_3A_4`, avant-bras droit
     - 147
   * - :math:`l_4`
     - :math:`A_4A_5`, bras droit
     - 79
   * - :math:`p_x`
     - décalage du stylo par rapport à :math:`A_3`, selon :math:`\vec{x}_2`
     - -16 (mesuré dans la CAO)
   * - :math:`p_y`
     - décalage du stylo par rapport à :math:`A_3`, selon :math:`\vec{y}_2`
     - 21 (mesuré dans la CAO)

Le stylo, noté :math:`P`, est fixé sur l'avant-bras gauche et n'est pas en :math:`A_3` :

.. math::
   :label: pen_offset

   \overrightarrow{A_3P} = p_x\,\vec{x}_2 + p_y\,\vec{y}_2

.. _five_bars_closure:

************************
Équations de fermeture
************************

Le mécanisme forme une boucle : en parcourant toutes les barres, on revient au point de départ.

.. math::

   \overrightarrow{A_1A_2} + \overrightarrow{A_2A_3} + \overrightarrow{A_3A_4} + \overrightarrow{A_4A_5} + \overrightarrow{A_5A_1} = \vec{0}

Avec :math:`\overrightarrow{A_4A_5} = -l_4\,\vec{x}_4` et :math:`\overrightarrow{A_5A_1} = -l_0\,\vec{x}_0`, on obtient :

.. math::
   :label: closure_vector

   l_1\,\vec{x}_1 + l_2\,\vec{x}_2 + l_3\,\vec{x}_3 - l_4\,\vec{x}_4 - l_0\,\vec{x}_0 = \vec{0}

En projetant dans :math:`R_0` à l'aide des changements de repère :

.. math::
   :label: closure

   \begin{cases}
   l_1\cos q_1 + l_2\cos q_2 + l_3\cos q_3 - l_4\cos q_4 - l_0 = 0 \\
   l_1\sin q_1 + l_2\sin q_2 + l_3\sin q_3 - l_4\sin q_4 = 0
   \end{cases}

Ces deux équations relient les quatre angles : si deux angles sont connus, les deux autres s'en déduisent, à un choix de configuration près.

La position du stylo s'obtient en allant de :math:`A_1` à :math:`A_3`, puis en ajoutant le décalage du stylo donné par l'équation :eq:`pen_offset` :

.. math::

   \overrightarrow{A_1P} = \overrightarrow{A_1A_2} + \overrightarrow{A_2A_3} + \overrightarrow{A_3P}
   = l_1\,\vec{x}_1 + l_2\,\vec{x}_2 + \underbrace{p_x\,\vec{x}_2 + p_y\,\vec{y}_2}_{\text{décalage du stylo}}

En projetant dans :math:`R_0` :

.. math::
   :label: pen_position

   \begin{cases}
   x = l_1\cos q_1 + (l_2 + p_x)\cos q_2 - p_y\sin q_2 \\
   y = l_1\sin q_1 + (l_2 + p_x)\sin q_2 + p_y\cos q_2
   \end{cases}

***************************
Modèle géométrique direct
***************************

Définition et objectif
======================

Le modèle géométrique direct (MGD) donne la position de l'organe terminal à partir des angles des moteurs.
Ici, il répond à la question : **où se trouve le stylo quand les moteurs sont aux angles** :math:`q_1` **et** :math:`q_4` **?**

.. math::

   (q_1,\ q_4) \longmapsto (x,\ y)

Obtention
=========

**1. Regrouper les termes connus.**
:math:`q_1` et :math:`q_4` étant connus, l'équation :eq:`closure_vector` donne le vecteur :math:`\overrightarrow{A_2A_4}` :

.. math::

   \overrightarrow{A_2A_4} = l_2\,\vec{x}_2 + l_3\,\vec{x}_3 = l_0\,\vec{x}_0 + l_4\,\vec{x}_4 - l_1\,\vec{x}_1

.. math::

   \begin{cases}
   D_x = l_0 + l_4\cos q_4 - l_1\cos q_1 \\
   D_y = l_4\sin q_4 - l_1\sin q_1
   \end{cases}
   \qquad
   d = \sqrt{D_x^2 + D_y^2}

**2. Éliminer** :math:`q_3` **pour obtenir** :math:`q_2`.
On isole le terme qui contient :math:`q_3` :

.. math::

   l_3\,\vec{x}_3 = \overrightarrow{A_2A_4} - l_2\,\vec{x}_2

On élève au carré. Comme :math:`\vec{x}_2` et :math:`\vec{x}_3` sont unitaires, :math:`q_3` disparaît :

.. math::

   l_3^2 = d^2 + l_2^2 - 2\,l_2\,\overrightarrow{A_2A_4}\cdot\vec{x}_2

Avec :math:`\vec{x}_2 = \cos q_2\,\vec{x}_0 + \sin q_2\,\vec{y}_0`, le produit scalaire se développe :

.. math::

   l_3^2 = d^2 + l_2^2 - 2\,l_2\,(D_x\cos q_2 + D_y\sin q_2)

On regroupe les termes en :math:`q_2` d'un seul côté :

.. math::

   D_x\cos q_2 + D_y\sin q_2 = \frac{l_2^2 + d^2 - l_3^2}{2\,l_2}

On note :math:`\delta` l'angle entre :math:`\vec{x}_0` et :math:`\overrightarrow{A_2A_4}` :

.. math::

   \delta = \operatorname{atan2}(D_y,\ D_x)
   \qquad
   D_x = d\cos\delta
   \qquad
   D_y = d\sin\delta

Le membre de gauche devient un seul cosinus, car :math:`\cos\delta\cos q_2 + \sin\delta\sin q_2 = \cos(q_2 - \delta)` :

.. math::

   d\cos(q_2 - \delta) = \frac{l_2^2 + d^2 - l_3^2}{2\,l_2}
   \quad\Longrightarrow\quad
   \cos(q_2 - \delta) = \frac{l_2^2 + d^2 - l_3^2}{2\,l_2\,d}

Un cosinus correspond à deux angles opposés, donc il y a deux solutions :

.. math::

   q_2 = \delta \pm \arccos\frac{l_2^2 + d^2 - l_3^2}{2\,l_2\,d}

Chaque signe correspond à une façon d'assembler le mécanisme : avec le signe +, :math:`A_3` est à gauche du vecteur :math:`\overrightarrow{A_2A_4}` ; avec le signe -, il est à droite.
Sur le schéma, :math:`A_3` est à gauche, du côté opposé au bâti. On garde donc le signe + :

.. math::

   q_2 = \operatorname{atan2}(D_y,\ D_x) + \arccos\frac{l_2^2 + d^2 - l_3^2}{2\,l_2\,d}

:math:`D_x`, :math:`D_y` et :math:`d` ne dépendent que de :math:`q_1` et :math:`q_4`, donc :math:`q_2` aussi.

**3. En déduire** :math:`q_3`.

.. math::

   q_3 = \operatorname{atan2}(D_y - l_2\sin q_2,\ D_x - l_2\cos q_2)

Cet angle n'est pas nécessaire pour calculer la position du stylo.

**4. Calculer la position du stylo, décalage compris.**
L'équation :eq:`pen_position` donne :math:`x` et :math:`y` en fonction de :math:`q_1` et :math:`q_2`.
On y remplace :math:`q_2` par l'expression obtenue à l'étape 2 :

.. math::

   \begin{cases}
   x = l_1\cos q_1 + l_2\cos q_2(q_1, q_4) + p_x\cos q_2(q_1, q_4) - p_y\sin q_2(q_1, q_4) \\
   y = l_1\sin q_1 + l_2\sin q_2(q_1, q_4) + p_x\sin q_2(q_1, q_4) + p_y\cos q_2(q_1, q_4)
   \end{cases}

La position :math:`(x, y)` ne dépend alors plus que de :math:`q_1` et :math:`q_4`, les angles des moteurs, que l'on commande.

Le décalage du stylo par rapport à :math:`A_3` intervient ici, par les termes en :math:`p_x = -16` mm et :math:`p_y = 21` mm.
Sans ces termes, on obtiendrait la position de :math:`A_3` et non celle du stylo.

**Condition d'existence.**
La chaîne ne peut se fermer que si :math:`|l_2 - l_3| \le d \le l_2 + l_3`, avec :math:`d \ne 0`.

Code Python
===========

Le code calcule directement :math:`A_3`, sans passer par les angles :math:`q_2` et :math:`q_3`.
Il utilise les deux composantes de :math:`\overrightarrow{A_2A_3}` : :math:`a` le long de :math:`\overrightarrow{A_2A_4}` et :math:`h` perpendiculairement.
Les deux écritures sont équivalentes : en notant :math:`\alpha` l'arc cosinus de l'étape 2, :math:`a = l_2\cos\alpha` et :math:`h = l_2\sin\alpha`.
Le décalage du stylo est ajouté à la fin, avec ``pen_dx`` pour :math:`p_x` et ``pen_dy`` pour :math:`p_y`.
Les longueurs sont en mètres et les angles en radians.

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_kinematics/five_bars_kinematics/kinematics.py
   :language: python
   :pyobject: forward_kinematics
   :caption: ``five_bars_kinematics/kinematics.py`` : modèle géométrique direct

Utilisation dans le projet
==========================

* **Suivi du stylo :** les moteurs ne mesurent que leurs angles. Dans un nœud ROS2, le MGD permettra d'en déduire la position du stylo.
* **Contrôle des commandes :** appliquer le MGD aux angles calculés par le modèle inverse doit redonner la position demandée.
* **Essais :** en simulation puis sur le système réel, comparer la position calculée à la position observée permet de chiffrer l'écart.

****************************
Modèle géométrique inverse
****************************

Définition et objectif
======================

Le modèle géométrique inverse (MGI) donne les angles des moteurs à partir de la position de l'organe terminal.
Ici, il répond à la question : **quels angles** :math:`q_1` **et** :math:`q_4` **envoyer aux moteurs pour placer le stylo en** :math:`(x, y)` **?**

.. math::

   (x,\ y) \longmapsto (q_1,\ q_4)

Obtention
=========

**1. Prendre en compte le décalage du stylo.**
Le point à atteindre est :math:`P`, pas :math:`A_3`. On exprime donc :math:`P` depuis :math:`A_2` :

.. math::

   \overrightarrow{A_2P} = (l_2 + p_x)\,\vec{x}_2 + p_y\,\vec{y}_2

:math:`A_2`, :math:`A_3` et :math:`P` appartiennent à la même barre, donc la distance :math:`r = A_2P` et l'angle :math:`\beta` entre :math:`\vec{x}_2` et :math:`\overrightarrow{A_2P}` sont constants, et contiennent tout le décalage :

.. math::

   r = \sqrt{(l_2 + p_x)^2 + p_y^2} \approx 142{,}56\ \text{mm}
   \qquad
   \beta = \operatorname{atan2}(p_y,\ l_2 + p_x) \approx 8{,}47°

**2. Calculer** :math:`q_1`.
On isole :math:`\overrightarrow{A_2P} = \overrightarrow{A_1P} - l_1\,\vec{x}_1`, puis on élève au carré. Avec :math:`d_1 = A_1P = \sqrt{x^2 + y^2}` :

.. math::

   r^2 = d_1^2 + l_1^2 - 2\,l_1\,(x\cos q_1 + y\sin q_1)

La résolution est la même que pour :math:`q_2` dans le modèle direct :

.. math::

   q_1 = \operatorname{atan2}(y,\ x) + \arccos\frac{l_1^2 + d_1^2 - r^2}{2\,l_1\,d_1}

Le signe + correspond au montage du robot, avec :math:`A_2` à gauche du vecteur :math:`\overrightarrow{A_1P}`.

**3. En déduire** :math:`q_2`.

.. math::

   q_2 = \operatorname{atan2}(y - l_1\sin q_1,\ x - l_1\cos q_1) - \beta

**4. Éliminer** :math:`q_3` **pour obtenir** :math:`q_4`.
:math:`q_1` et :math:`q_2` étant connus, l'équation :eq:`closure_vector` donne le vecteur :math:`\overrightarrow{A_5A_3}` :

.. math::

   \overrightarrow{A_5A_3} = l_4\,\vec{x}_4 - l_3\,\vec{x}_3 = l_1\,\vec{x}_1 + l_2\,\vec{x}_2 - l_0\,\vec{x}_0

.. math::

   \begin{cases}
   E_x = l_1\cos q_1 + l_2\cos q_2 - l_0 \\
   E_y = l_1\sin q_1 + l_2\sin q_2
   \end{cases}
   \qquad
   d_5 = \sqrt{E_x^2 + E_y^2}

On isole :math:`l_3\,\vec{x}_3 = l_4\,\vec{x}_4 - \overrightarrow{A_5A_3}`, puis on élève au carré et on résout de la même façon :

.. math::

   q_4 = \operatorname{atan2}(E_y,\ E_x) - \arccos\frac{l_4^2 + d_5^2 - l_3^2}{2\,l_4\,d_5}

Le signe - correspond au montage du robot, avec :math:`A_4` à droite du vecteur :math:`\overrightarrow{A_5A_3}`.

**5. En déduire** :math:`q_3`, qui n'est pas nécessaire pour commander les moteurs :

.. math::

   q_3 = \operatorname{atan2}(l_4\sin q_4 - E_y,\ l_4\cos q_4 - E_x)

**Conditions d'existence.**
Le point est atteignable si :math:`|l_1 - r| \le d_1 \le l_1 + r` et :math:`|l_4 - l_3| \le d_5 \le l_4 + l_3`, avec :math:`d_1` et :math:`d_5` non nuls.

Code Python
===========

Comme pour le modèle direct, le code construit les points :math:`A_2`, :math:`A_3` et :math:`A_4`, puis calcule les angles.
La variable ``phi`` correspond à :math:`q_2`.

.. literalinclude:: ../../../../mujoco/five_bars_ws/src/five_bars_kinematics/five_bars_kinematics/kinematics.py
   :language: python
   :pyobject: inverse_kinematics
   :caption: ``five_bars_kinematics/kinematics.py`` : modèle géométrique inverse

Utilisation dans le projet
==========================

* **Package de contrôle** (:ref:`five_bars_ros2_package`) : le nœud ROS2 recevra une position du stylo, appellera le MGI, puis publiera ``[q1, q4]`` en radians. Le contrôleur ``forward_position_controller`` de l'espace de travail attend ces deux angles sur le topic ``/forward_position_controller/commands``.
* **Dessin** (:ref:`five_bars_drawing`) : un dessin est une suite de points :math:`(x, y)`. Le MGI convertit chaque point en angles moteurs.

.. note::

   Les limites de débattement des moteurs seront à prendre en compte dans la commande, à partir du fichier ``five_bars_description/config/geometry.yaml``.
