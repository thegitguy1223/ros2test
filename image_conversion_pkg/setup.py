from setuptools import setup

package_name = 'image_conversion_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/image_conversion_launch.py']),
        ('share/' + package_name + '/srv', ['srv/SetMode.srv']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='YOUR_NAME',
    maintainer_email='YOUR_EMAIL',
    description='ROS2 image conversion node',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'image_conversion_node = image_conversion_pkg.image_conversion_node:main',
        ],
    },
)
