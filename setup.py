from setuptools import setup

with open("README.md", "r") as f:
    long_description = f.read()

setup(
    name="ignixip",
    version="1.0.0",
    description="IP intelligence from the command line",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Ignix",
    author_email="hello@ignix.co.uk",
    url="https://ignixip.com",
    scripts=["ignixip"],
    python_requires=">=3.7",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Information Technology",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Topic :: Security",
        "Topic :: System :: Networking",
    ],
)
