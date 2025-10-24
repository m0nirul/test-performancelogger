from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="test-performancelogger",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python tool to log and analyze performance metrics during test execution.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/test-performancelogger",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Framework :: Pytest",
        "Topic :: Software Development :: Testing",
        "Development Status :: 3 - Alpha",
    ],
    python_requires=">=3.7",
    install_requires=[
        "pytest>=7.0",
        "psutil>=5.9.0",
    ],
    entry_points={
        "pytest11": [
            "performancelogger = test_performancelogger",
        ]
    },
)
