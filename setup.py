from setuptools import find_packages,setup
from typing import List

def get_requirements(file_path:str)->List[str]:
    get_requirements
    
setup(
    name='MlProject',
    version='0.0.1',
    author='Divyanshu',
    author_email='divyanshu5923m@gmail.com',
    packages=find_packages(),
    # install_requires=['pandas','numpy','seaborn']
    install_requires=get_requirements('requirements.txt')
)