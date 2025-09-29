<!-- Specify Gazebo color for the base_link -->
<gazebo reference="base_link">
    <visual>
        <material> <!-- Black -->
            <ambient>0 0 0 1</ambient>
            <diffuse>0 0 0 1</diffuse>
            <specular>0 0 0 1</specular>
            <emissive>0 0 0 1</emissive>
        </material>
    </visual>
</gazebo>

<!-- Gazebo friction and material properties for left_wheel -->
<gazebo reference="left_wheel">
    <collision>
        <surface>
            <friction>
                <ode>
                    <mu>5.0</mu>
                    <mu2>0.5</mu2>
                </ode>
            </friction>
        </surface>
    </collision>
</gazebo>

<!-- Gazebo friction and material properties for right_wheel -->
<gazebo reference="right_wheel">
    <collision>
        <surface>
            <friction>
                <ode>
                    <mu>5.0</mu>
                    <mu2>0.5</mu2>
                </ode>
            </friction>
        </surface>
    </collision>
</gazebo>

<!-- Gazebo friction and material properties for front_caster -->
<gazebo reference="front_caster">
    <collision>
        <surface>
            <friction>
                <ode>
                    <mu>5.0</mu>
                    <mu2>0.5</mu2>
                </ode>
            </friction>
        </surface>
    </collision>
</gazebo>

<!-- Gazebo friction and material properties for back_caster -->
<gazebo reference="back_caster">
    <collision>
        <surface>
            <friction>
                <ode>
                    <mu>5.0</mu>
                    <mu2>0.5</mu2>
                </ode>
            </friction>
        </surface>
    </collision>
</gazebo>

<!-- Gazebo plugin for differential drive controller -->

<!-- Differential Drive Plugin -->
<gazebo>
    <plugin
        filename="libignition-gazebo-diff-drive-system.so"
        name="ignition::gazebo::systems::DiffDrive">
        <left_joint>base_link_left_wheel_joint</left_joint>
        <right_joint>base_link_right_wheel_joint</right_joint>
        <wheel_separation>0.4</wheel_separation>
        <wheel_radius>0.025</wheel_radius>
        <odom_publish_frequency>20</odom_publish_frequency>
        <topic>cmd_vel</topic>
        <odom_topic>odom</odom_topic>
        <tf_topic>tf</tf_topic>
        <frame_id>odom</frame_id>
        <child_frame_id>base_footprint</child_frame_id>
    </plugin>
</gazebo>

<!-- Gazebo configuration for the front laser sensor -->

<gazebo>
    <plugin
    filename="libignition-gazebo-sensors-system"
    name="ignition::gazebo::systems::Sensors">
    <!-- use ogre2 if ogre v2.x is installed, otherwise use ogre -->
    <render_engine>ogre2</render_engine>
    </plugin>
</gazebo>
<gazebo reference="front_laser">
    <sensor type="gpu_lidar" name="head_hokuyo_sensor">
        <pose relative_to='lidar_frame'>0 0 0 0 0 0</pose>
        <always_on>1</always_on>
        <visualize>true</visualize>
        <update_rate>20</update_rate>
        <topic>/scan</topic>
        <ray>
            <scan>
                <horizontal>
                    <samples>720</samples>
                    <resolution>1</resolution>
                    <min_angle>-1.570796</min_angle>
                    <max_angle>1.570796</max_angle>
                </horizontal>
            </scan>
            <range>
                <min>0.20</min>
                <max>10.0</max>
                <resolution>0.01</resolution>
            </range>
            <noise>
                <type>gaussian</type>
                <mean>0.0</mean>
                <stddev>0.01</stddev>
            </noise>
        </ray>
    </sensor>
</gazebo>
