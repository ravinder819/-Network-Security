''' 
the setup.py file is an essential part of packaging 
and distributing Python projects. it is used by setuptools 
(or  distutils in older python versions) to define the configuration of 
the project ,such as its metadata ,dependencies ,entry points ,and 
other relevant information.

'''

from setuptools import setup, find_packages
from typing import List

def get_requirements() -> List[str]:
    """ 
    This function will return the list of requirements 
    mentioned in the requirements.txt file 
    """

    requirement_lst: List[str] = []
    
    try:
        with open("requirements.txt") as file:
            lines = file.readlines()

            for line in lines:
                requirement =line.strip()

                if requirement and requirement!='-e .':
                    requirement_lst.append(requirement)
            
    except FileNotFoundError:
        print("requirements.txt file not found.")

    return requirement_lst

setup(
    name="network_security",
    version="0.0.1",
    author="Ravinder Singh",
    author_email="ravindersingh69810@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements()
)