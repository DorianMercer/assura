from setuptools import setup, find_packages

setup(
    name="assura",
    version="1.2.0",
    description="Insurance policy & claims management",
    packages=find_packages(),
    install_requires=["Flask>=1.1"],
)
