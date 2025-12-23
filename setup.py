from setuptools import setup, find_packages

setup(
    name="language-translator",
    version="1.0.0",
    description="A comprehensive language translator supporting 20+ languages",
    author="Your Name",
    package_dir={"": "src"},
    packages=find_packages("src"),
    python_requires=">=3.9",
    install_requires=[
        "Flask==2.3.3",
        "Flask-CORS==4.0.0",
        "python-dotenv==1.0.0",
        "requests==2.31.0",
        "click==8.1.7",
    ],
    entry_points={
        "console_scripts": [
            "translate=core.cli:main",
        ],
    },
)
