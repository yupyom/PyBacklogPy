from setuptools import setup, find_packages

setup(
    name='pybacklogpy',
    version='1.0.0',
    author='yupyom',
    author_email='yupyom@yupyom.com',
    url='https://yupyom.github.io/PyBacklogPy/',
    description='A library for backlog api',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    license='Apache License 2.0',
    python_requires='>=3.5',
    install_requires=['requests>=2.31.0'],
    packages=find_packages(),
    classifiers=[
        'License :: OSI Approved :: Apache Software License',
        'Programming Language :: Python :: 3.5',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Natural Language :: Japanese',
    ],
)
