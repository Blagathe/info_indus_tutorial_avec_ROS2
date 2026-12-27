"""Teste le nœud five_bars_control lancé seul, sans robot ni simulation.

Chaque test publie une cible, attend la réponse du nœud dans /rosout, puis regarde
les commandes publiées. Une cible refusée ne doit produire aucune commande.
"""
import math
import os
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

import rclpy
import yaml
from ament_index_python.packages import get_package_share_directory
from five_bars_kinematics import Geometry, inverse_kinematics
from five_bars_mujoco.sim import FiveBarsSim
from geometry_msgs.msg import PointStamped
from rcl_interfaces.msg import Log
from rclpy.qos import DurabilityPolicy, QoSProfile
from std_msgs.msg import Float64MultiArray

# Réseau ROS2 à part : le test ne doit jamais commander un robot ou une simulation en cours.
os.environ["ROS_DOMAIN_ID"] = "87"
os.environ["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "LOCALHOST"

TIMEOUT = 10.0  # s
VALID_TARGETS = [(0.06, 0.15), (0.08, 0.13)]  # milieu et coin de la zone de dessin (m)
# Une cible par limite : seul l'angle indiqué sort de ses bornes.
OUT_OF_LIMITS = {
    "q1 trop petit": (0.018, 0.080),
    "q1 trop grand": (0.008, 0.124),
    "q4 trop petit": (0.142, 0.162),
    "q4 trop grand": (0.198, 0.004),
}
# Les pièces montées en A2 et A4 se touchent à 30 mm (rayon de 15 mm, CAO) ; marge de 5 mm.
MIN_A2_A4 = 0.035  # m
# Angles dans les limites des moteurs, mais A2 et A4 trop proches.
COLLISION_TARGETS = [(0.11, -0.080), (0.13, -0.065), (0.12, -0.065)]
NEAR_COLLISION_TARGET = (0.12, -0.060)  # A2A4 = 42 mm : proche, mais sans collision


def distance_a2_a4(q1, q4):
    """Distance entre les axes A2 et A4 (m), lue dans la simulation MuJoCo."""
    sim = FiveBarsSim()
    assert sim.solve_closure(q1, q4), "la simulation ne peut pas prendre cette position"
    a2, a4 = sim.data.site("A2").xpos, sim.data.site("A4").xpos
    return math.dist(a2, a4)


class TestControlNode(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        share = Path(get_package_share_directory("five_bars_description"))
        cls.config = yaml.safe_load((share / "config" / "geometry.yaml").read_text(encoding="utf-8"))
        g = cls.config["geometry"]
        cls.geometry = Geometry(g["l0"], g["l1"], g["l2"], g["l3"], g["l4"], g["pen_dx"], g["pen_dy"])

        with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as f:
            yaml.safe_dump({"five_bars_control": {"ros__parameters": {
                "geometry": g, "limits": cls.config["limits"]}}}, f)
        cls.params_file = f.name
        cls.process = subprocess.Popen(
            [os.environ["FIVE_BARS_CONTROL_NODE"], "--ros-args", "--params-file", cls.params_file])

        rclpy.init()
        cls.node = rclpy.create_node("test_control_node")
        cls.commands = []
        cls.logs = []
        cls.publisher = cls.node.create_publisher(PointStamped, "/five_bars/pen_target", 10)
        cls.node.create_subscription(
            Float64MultiArray, "/forward_position_controller/commands",
            lambda msg: cls.commands.append(list(msg.data)), 10)
        cls.node.create_subscription(
            Log, "/rosout", cls.on_log,
            QoSProfile(depth=100, durability=DurabilityPolicy.TRANSIENT_LOCAL))
        cls.ready = cls.wait_for(
            lambda: cls.publisher.get_subscription_count() == 1
            and cls.node.count_publishers("/forward_position_controller/commands") == 1
            and "five_bars_control" in cls.node.get_node_names())

    @classmethod
    def tearDownClass(cls):
        cls.process.terminate()
        cls.process.wait(timeout=TIMEOUT)
        cls.node.destroy_node()
        rclpy.shutdown()
        os.remove(cls.params_file)

    @classmethod
    def on_log(cls, msg):
        if msg.name == "five_bars_control":
            cls.logs.append(msg.msg)

    @classmethod
    def wait_for(cls, condition):
        end = time.monotonic() + TIMEOUT
        while not condition():
            if time.monotonic() > end:
                return False
            rclpy.spin_once(cls.node, timeout_sec=0.05)
        return True

    def setUp(self):
        self.assertTrue(self.ready, "le nœud five_bars_control n'a pas démarré")
        self.commands.clear()
        self.logs.clear()

    def send(self, x, y):
        """Publie une cible et renvoie la réponse écrite par le nœud."""
        self.logs.clear()
        msg = PointStamped()
        msg.point.x, msg.point.y = x, y
        self.publisher.publish(msg)
        self.assertTrue(self.wait_for(lambda: self.logs), "aucune réponse du nœud")
        return self.logs[0]

    def assert_refused(self, x, y, reason):
        self.commands.clear()
        self.assertIn(reason, self.send(x, y))
        # Une cible valide envoyée ensuite doit être la seule à produire une commande.
        self.assert_accepted(*VALID_TARGETS[0])

    def assert_accepted(self, x, y):
        self.send(x, y)
        self.assertTrue(self.wait_for(lambda: self.commands), "aucune commande publiée")
        self.assertEqual(len(self.commands), 1, "une cible refusée a produit une commande")
        for value, expected in zip(self.commands[0], inverse_kinematics(x, y, self.geometry), strict=True):
            self.assertAlmostEqual(value, expected, delta=1e-9)

    def test_valid_target_is_sent_to_motors(self):
        for x, y in VALID_TARGETS:
            with self.subTest(x=x, y=y):
                self.commands.clear()
                self.assert_accepted(x, y)

    def test_target_outside_joint_limits_is_refused(self):
        for limit, (x, y) in OUT_OF_LIMITS.items():
            with self.subTest(limit=limit):
                q = inverse_kinematics(x, y, self.geometry)
                self.assertIsNotNone(q, "le point doit rester atteignable par les bras")
                outside = [
                    name for name, value in zip(("q1", "q4"), q)
                    if not self.config["limits"][name][0] <= value <= self.config["limits"][name][1]]
                self.assertEqual(outside, [limit[:2]], "la cible ne teste pas la bonne limite")
                self.assert_refused(x, y, "hors limites")

    def test_unreachable_target_is_refused(self):
        self.assert_refused(0.5, 0.5, "inatteignable")

    def angles_within_limits(self, x, y):
        """Renvoie les angles de la cible, après avoir vérifié qu'ils respectent les limites."""
        q = inverse_kinematics(x, y, self.geometry)
        self.assertIsNotNone(q, "le point doit rester atteignable par les bras")
        for name, value in zip(("q1", "q4"), q):
            low, high = self.config["limits"][name]
            self.assertTrue(low <= value <= high, f"{name} doit rester dans ses limites")
        return q

    def test_target_causing_arm_collision_is_refused(self):
        for x, y in COLLISION_TARGETS:
            with self.subTest(x=x, y=y):
                q = self.angles_within_limits(x, y)
                self.assertLess(distance_a2_a4(*q), MIN_A2_A4,
                                "la cible ne provoque pas de collision")
                self.assert_refused(x, y, "collision")

    def test_target_near_collision_is_accepted(self):
        q = self.angles_within_limits(*NEAR_COLLISION_TARGET)
        self.assertGreater(distance_a2_a4(*q), MIN_A2_A4)
        self.assert_accepted(*NEAR_COLLISION_TARGET)


if __name__ == "__main__":
    unittest.main(verbosity=2)
