from setuptools import setup, find_packages

setup(
    name='calculator_project_package',
    version='1.0.0',
    packages=find_packages(),
    description='A simple calculator package',
    author='Kashish Gupta',
    install_requires=[],
    include_package_data=True,
    package_data={
        'calculator_project_package': ['data/*.ini'],
    },
)
