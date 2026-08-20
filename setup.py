from setuptools import setup, find_packages

NAME = 'AI Video Subtitle'
VERSION = '3.0.0'

with open('requirements.txt', encoding='utf-8') as f:
    requirements = f.read().splitlines()

setup(
    name=NAME,
    version=VERSION,
    packages=find_packages(),
    install_requires=requirements
)
