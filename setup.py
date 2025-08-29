from setuptools import setup, find_packages

setup(
    name="hospital_cli",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "Click",
        "SQLAlchemy"
    ],
    entry_points={
        'console_scripts': [
            'hospital_cli = hospital_cli.cli:cli',
        ],
    },
)
