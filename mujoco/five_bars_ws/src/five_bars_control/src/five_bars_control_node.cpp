#include <cmath>
#include <memory>

#include "five_bars_control/five_bars_control_parameters.hpp"
#include "five_bars_kinematics/kinematics.hpp"
#include "geometry_msgs/msg/point_stamped.hpp"
#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64_multi_array.hpp"

using geometry_msgs::msg::PointStamped;
using std_msgs::msg::Float64MultiArray;

class FiveBarsControlNode : public rclcpp::Node
{
public:
  FiveBarsControlNode()
  : Node("five_bars_control")
  {
    // Lecture des paramètres
    param_listener_ = std::make_shared<five_bars_control::ParamListener>(
      get_node_parameters_interface());
    params_ = param_listener_->get_params();
    const auto & g = params_.geometry;
    geometry_ = {g.l0, g.l1, g.l2, g.l3, g.l4, g.pen_dx, g.pen_dy};

    // Connexions du nœud
    publisher_ = create_publisher<Float64MultiArray>(
      "/forward_position_controller/commands", 10);
    subscription_ = create_subscription<PointStamped>(
      "/five_bars/pen_target", 10,
      [this](const PointStamped & msg) {onTarget(msg);});
  }

private:
  // Convertit une position du stylo en angles moteurs, puis publie la commande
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

    // Distance entre les axes A2 et A4 : trop courte, les deux bras se touchent
    const auto & g = geometry_;
    const double dx = g.l0 + g.l4 * std::cos(q->q4) - g.l1 * std::cos(q->q1);
    const double dy = g.l4 * std::sin(q->q4) - g.l1 * std::sin(q->q1);
    const double a2_a4 = std::hypot(dx, dy);
    if (a2_a4 < lim.min_a2_a4) {
      RCLCPP_WARN(
        get_logger(), "Cible refusée : collision entre les bras (A2A4=%.1f mm)", 1000 * a2_a4);
      return;
    }

    Float64MultiArray command;
    command.data = {q->q1, q->q4};
    publisher_->publish(command);
    RCLCPP_INFO(get_logger(), "Commande : q1=%.3f, q4=%.3f", q->q1, q->q4);
  }

  std::shared_ptr<five_bars_control::ParamListener> param_listener_;
  five_bars_control::Params params_;
  five_bars_kinematics::Geometry geometry_{};
  rclcpp::Publisher<Float64MultiArray>::SharedPtr publisher_;
  rclcpp::Subscription<PointStamped>::SharedPtr subscription_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<FiveBarsControlNode>());
  rclcpp::shutdown();
  return 0;
}
