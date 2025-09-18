import os
from glob import glob
from setuptools import setup

package_name = 'my_rb1_gazebo'

def generate_paths(dir_name):
    paths = glob(dir_name + '/**', recursive=True)
    paths = [path for path in paths if os.path.isfile(path)]
    paths = sorted(list(set(['/'.join(path.split('/')[0:-1]) for path in paths])))
    paths = [(os.path.join('share', package_name, path), glob(path + '/*.*')) for path in paths]
    return paths

setup(
    name=package_name,
    version='0.0.0',
    packages=[],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ] + generate_paths('launch'),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mhluchofer',
    maintainer_email='mhlucho@hotmail.com',
    description='Gazebo launch files for RB1 robot',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={},
)
