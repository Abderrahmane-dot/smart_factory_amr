import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'smart_factory_amr'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.world')),
        (os.path.join('share', package_name, 'maps'), glob('maps/*')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Abdoul',
    maintainer_email='abdoul@example.com',
    description='Smart Factory AMR Navigation in ROS 2',
    license='MIT',
    entry_points={
        'console_scripts': [
            'factory_mission = smart_factory_amr.factory_mission:main',
        ],
    },
)
