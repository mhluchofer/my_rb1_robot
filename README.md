# RB1 Robot Simulation for ROS 2 & Gazebo (Ignition)

## Descripción
Robot RB1 para simulación en ROS 2 y Gazebo (Ignition). Incluye:

- Plugins de Differential Drive para control de ruedas.
- Sensor de Laser Scanner con publicación en `/scan`.
- Nodo `parameter_bridge` para conectar topics entre ROS 2 e Ignition.
- Archivos de lanzamiento (`launch`) para spawnear el robot en mundos vacíos y simular su comportamiento.

Este proyecto corresponde al **Checkpoint 1** de la Masterclass de Robot Developer, preparado para pruebas de movimiento y lectura de sensores en ROS 2.

## Contenido del repositorio
- `urdf/my_rb1_robot.urdf` — Descripción completa del robot.
- `launch/spawn.launch.py` — Lanzamiento del robot en Gazebo.
- `launch/empty_world.launch.py` — Mundo vacío para simulación.
- Configuraciones de plugins y bridges ROS 2 ↔ Gazebo.

## Uso rápido
1. Construir workspace de ROS 2:  
```bash
cd ~/ros2_ws
colcon build && source install/setup.bash
