#!/usr/bin/env python

import rospy
from my_rb1_ros.srv import Rotate, RotateResponse
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
import math
import tf

class RotateRobotService:
    def __init__(self):
        rospy.init_node('rotate_service_node')
        self.pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        self.odom_sub = rospy.Subscriber('/odom', Odometry, self.odom_callback)
        self.yaw = 0.0
        self.last_yaw = 0.0  # Para calcular incrementos
        self.service = rospy.Service('/rotate_robot', Rotate, self.handle_rotate)
        rospy.loginfo("Rotate Service Ready")
        rospy.spin()

    def odom_callback(self, msg):
        orientation_q = msg.pose.pose.orientation
        _, _, self.yaw = tf.transformations.euler_from_quaternion([
            orientation_q.x,
            orientation_q.y,
            orientation_q.z,
            orientation_q.w
        ])

    def normalize_angle(self, angle):
        """Mantiene ángulo en el rango [-pi, pi]"""
        while angle > math.pi:
            angle -= 2 * math.pi
        while angle < -math.pi:
            angle += 2 * math.pi
        return angle

    def handle_rotate(self, req):
        rospy.loginfo("Service Requested: rotate {} degrees".format(req.degrees))
        target_angle = math.radians(req.degrees)

        twist = Twist()
        rate = rospy.Rate(20)

        # Determinar sentido de giro
        angular_speed = 0.5
        twist.angular.z = angular_speed if target_angle > 0 else -angular_speed

        # Inicializar rotación acumulada
        rotated_total = 0.0
        self.last_yaw = self.yaw

        while not rospy.is_shutdown():
            # Diferencia incremental de yaw desde última lectura
            delta_yaw = self.normalize_angle(self.yaw - self.last_yaw)
            rotated_total += delta_yaw
            self.last_yaw = self.yaw

            # Verificar si alcanzó el ángulo deseado
            if abs(rotated_total) >= abs(target_angle):
                break

            self.pub.publish(twist)
            rate.sleep()

        # Detener el robot
        twist.angular.z = 0
        self.pub.publish(twist)
        rospy.loginfo("Rotation Completed: {:.2f} degrees".format(math.degrees(rotated_total)))

        return RotateResponse(result="Rotation of {} degrees completed".format(req.degrees))

if __name__ == '__main__':
    try:
        RotateRobotService()
    except rospy.ROSInterruptException:
        pass
