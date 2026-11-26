import subprocess

from setuptools import setup, find_packages


def get_version():
    commit_hash = subprocess.check_output(
        ["git", "rev-parse", "HEAD"],
        text=True
    ).strip()

    return f"0.0.0+g{commit_hash}"


setup(
    name="lab9-calculator",
    version=get_version(),
    description="Simple calculator library for CI/CD lab 9",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.10",
)
