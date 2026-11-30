from setuptools import find_packages, setup
from typing import List

def get_requirements(file_path: str) -> List[str]:
    with open(file_path) as file_obj:
        return [
            req.strip()
            for req in file_obj.readlines()
            if req.strip() and not req.strip().startswith("-e")
        ]
        

setup(
    name='DSmlproject',
    version='0.0.1',
    author='Kanchan',
    author_email='kanchannazare08@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)