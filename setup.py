from setuptools import setup, find_packages

setup(
    name="xlsx-to-csv-converter",
    version="1.0.0",
    description="GUI application to convert XLSX files to CSV with Cyrillic support",
    author="Assistant",
    author_email="assistant@example.com",
    packages=find_packages(),
    install_requires=[
        "pandas",
        "openpyxl"
    ],
    entry_points={
        'console_scripts': [
            'xlsx-to-csv-converter=xlsx_to_csv_app:main',
        ],
    },
    python_requires='>=3.6',
)