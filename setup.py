from setuptools import find_packages, setup

package_name = 'cocotrack_rpi'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='harii',
    maintainer_email='hariprasathkr01122004@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "SerialHandler_rpi=cocotrack_rpi.SerialHandler_rpi:main",
        ],
    },
)
