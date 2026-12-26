"""Compare les versions C++ et Python des modèles géométriques à 1e-12 près.

La bibliothèque C++ est chargée dans le processus Python avec ctypes : les deux
versions reçoivent exactement les mêmes nombres, sans conversion en texte.
"""
import ctypes
import math
import os
import unittest
from dataclasses import astuple, asdict, fields

from five_bars_kinematics import Geometry, forward_kinematics, inverse_kinematics
from five_bars_mujoco.sim import FiveBarsSim

TOL = 1e-12  # m ou rad : très au-dessus des arrondis des double, très en dessous des autres tests

Q_GRID_DEG = [(q1, q4) for q1 in range(30, 171, 10) for q4 in range(10, 151, 10)]
XY_GRID = [(x / 100, y / 100) for x in range(-10, 26) for y in range(0, 27)]


class CGeometry(ctypes.Structure):
    """Même ordre de champs que la structure Geometry du C++."""

    _fields_ = [(f.name, ctypes.c_double) for f in fields(Geometry)]


class TestCppPythonConsistency(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.lib = ctypes.CDLL(os.environ["FIVE_BARS_KINEMATICS_C_API"])
        for function in (cls.lib.five_bars_forward, cls.lib.five_bars_inverse):
            function.argtypes = [ctypes.c_double, ctypes.c_double,
                                 ctypes.POINTER(CGeometry), ctypes.POINTER(ctypes.c_double)]
            function.restype = ctypes.c_int
        cls.geometry = Geometry(**asdict(FiveBarsSim().geometry))
        cls.c_geometry = CGeometry(*astuple(cls.geometry))

    def call_cpp(self, function, a, b):
        out = (ctypes.c_double * 2)()
        return tuple(out) if function(a, b, ctypes.byref(self.c_geometry), out) else None

    def assert_same(self, python, cpp):
        self.assertEqual(python is None, cpp is None, f"Python : {python}, C++ : {cpp}")
        if python is not None:
            for p, c in zip(python, cpp):
                self.assertAlmostEqual(p, c, delta=TOL)

    def test_forward_kinematics(self):
        # Sans ce cas valide, deux versions vides seraient déclarées identiques.
        self.assertIsNotNone(forward_kinematics(math.radians(110), math.radians(60), self.geometry))
        for q1d, q4d in Q_GRID_DEG:
            with self.subTest(q1_deg=q1d, q4_deg=q4d):
                q1, q4 = math.radians(q1d), math.radians(q4d)
                self.assert_same(forward_kinematics(q1, q4, self.geometry),
                                 self.call_cpp(self.lib.five_bars_forward, q1, q4))

    def test_inverse_kinematics(self):
        self.assertIsNotNone(inverse_kinematics(0.07, 0.17, self.geometry))
        for x, y in XY_GRID:
            with self.subTest(x=x, y=y):
                self.assert_same(inverse_kinematics(x, y, self.geometry),
                                 self.call_cpp(self.lib.five_bars_inverse, x, y))


if __name__ == "__main__":
    unittest.main(verbosity=2)
