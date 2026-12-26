// Interface C des modèles géométriques, réservée aux tests : ctypes (Python) ne sait
// appeler que des fonctions C. Les réels sont transmis en binaire, donc sans arrondi.

#include "five_bars_kinematics/kinematics.hpp"

using five_bars_kinematics::Geometry;

extern "C" {

/// Renvoie 1 et remplit out = (x, y), ou 0 si la configuration est impossible.
int five_bars_forward(double q1, double q4, const Geometry * geometry, double * out)
{
  const auto p = five_bars_kinematics::forwardKinematics({q1, q4}, *geometry);
  if (!p) {
    return 0;
  }
  out[0] = p->x;
  out[1] = p->y;
  return 1;
}

/// Renvoie 1 et remplit out = (q1, q4), ou 0 si le point n'est pas atteignable.
int five_bars_inverse(double x, double y, const Geometry * geometry, double * out)
{
  const auto q = five_bars_kinematics::inverseKinematics({x, y}, *geometry);
  if (!q) {
    return 0;
  }
  out[0] = q->q1;
  out[1] = q->q4;
  return 1;
}

}  // extern "C"
