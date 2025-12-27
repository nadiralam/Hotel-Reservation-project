from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()


setup(
    name = "Hotel Reservation project",
    version = "0.1",
    author = "Md Nadir Alam",
    packages = find_packages(),
    install_requires = requirements,
)