import os
import re
import subprocess

from setuptools import setup, find_packages


def get_version():
    ref_type = os.getenv("GITHUB_REF_TYPE", "")
    ref_name = os.getenv("GITHUB_REF_NAME", "")

    if ref_type == "tag":
        pattern = r"v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"

        if not re.fullmatch(pattern, ref_name):
            raise ValueError(
                f"Invalid SemVer tag: {ref_name}"
            )

        tag_commit = subprocess.check_output(
            ["git", "rev-parse", f"refs/tags/{ref_name}^{{commit}}"],
            text=True
        ).strip()

        current_commit = subprocess.check_output(
            ["git", "rev-parse", "HEAD"],
            text=True
        ).strip()

        if tag_commit != current_commit:
            raise ValueError("Git tag does not match current commit")

        return ref_name[1:]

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
