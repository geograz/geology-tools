# geology-tools

This repository was originally created to collect tools that I created as an aid for my academic and professional work in geology and geotechnics.

I reused it then to share code for my first book **Engineering Geology in the Face of Uncertainty** (2027) which can be found here: https://www.routledge.com/Engineering-Geology-in-the-Face-of-Uncertainty/Erharter/p/book/9781041066019


## repository structure

```
Parametric_Rockmass_Studies
├── src_misc			- contains miscellaneous codes
│   ├── DistributionTypes.py			- Script creates a visualization of 4 different types of statistical distributions.
│   ├── Lorenz.py			- Script creates a visualization of the Lorenz attractor.
│   ├── MonteCarlo_pi.py			- Script creates a visualization of how the number pi can be approximated with Monte-Carlo simulation.
│   ├── PlotTypes.py			- Script creates various plot types for demonstration purposes of the plot types.
│   ├── RandomField_REV.py			- Script creates a plot to visualize random fields and the determination of representative elementary volumes for parameters.
│   ├── Randomness.py			- Script creates creates a plot to visualize different statistics of random fields / randomness in general.
│   ├── RockCycle.py			- Script creates a visualization of the rock cycle as a directed cyclic graph.
├── src_rockmass			- contains codes for either (hard rock) structural geological or rock engineering purposes
│   ├── apparent dip calculator.py			- Script for calculation of the apparent dip.
│   ├── mean orientation calculator.py			- Script calculates the mean orientation of structural geological data via vector summation from .csv spreadsheets.
│   ├── RM_lib.py			- Script that computes rockmass parameters for a set of multiple input parameters based on the Hoek Brown failure criterion.
│   ├── RM_main.py			- script that computes rockmass parameters for a set of multiple input parameters based on the Hoek Brown failure criterion.
│   ├── stereonet.py			- Script plots great circles and poles of structural geological orientation data onto a lower hemisphere projection.
├── src_uncertainty			- contains codes for ground-related uncertainty related work
│   ├── MonteCarlo_Vermeer.py			- Script does an exemplary Monte-Carlo simulation for tunnel face stability based on Vermeer et al. (2002).
│   ├── PyMC_example.py			- Script does an exemplary Bayesian linear regression for demonstration purposes.
│   ├── RandomField.py			- Script plots exemplary anisotropic random fields of a slope model.
│   ├── Well_Maps.py			- Script plots various maps with data to visualize parameter interpolation techniques and spatial uncertainty estimation techniques.
├── .gitignore
├── LICENSE.txt			- file with specifications of the applied MIT License
├── pyproject.toml			- dependency file to use with uv
├── README.md
├── uv.lock			- frozen environment specification
```


## Requirements

The environment is set up `uv` https://docs.astral.sh/uv/


## reservations
No guaranty is given on the flawless functionality of the codes and the repository is licensed under the "MIT license".


## Contact
Contact me via [LinkedIn](https://www.linkedin.com/in/georg-h-erharter-b514b4125/) for inquiries. 
