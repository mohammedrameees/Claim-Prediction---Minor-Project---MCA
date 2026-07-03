from setuptools import setup, find_packages

setup(
    name="insurance-claim-prediction",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "flask",
        "pandas",
        "scikit-learn",
        "wfastcgi",
        "numpy",
        "xgboost"
    ],
    author="Insurance AI Team",
    description="AI-powered Insurance Claim Prediction System",
)
