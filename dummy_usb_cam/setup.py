from setuptools import setup

package_name = 'dummy_usb_cam'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    package_data={
        package_name: ['test_image.png'],  # <-- add this
    },
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/dummy_usb_cam_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='YOUR_NAME',
    maintainer_email='YOUR_EMAIL',
    description='Dummy USB camera publisher',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'dummy_usb_cam_node = dummy_usb_cam.dummy_usb_cam_node:main',
        ],
    },
)
