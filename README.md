# geology-tools

This repository was originally created to collect tools that I created as an aid for my academic and professional work in geology and geotechnics.

I reused it then to share code for my first book **Engineering Geology in the Face of Uncertainty** (2026) which can be found as an OpenAccess book under this link.


## repository structure

```
Parametric_Rockmass_Studies
├── src_misc			- contains miscellaneous codes for different not further specified things and visualizations
│   ├── G_animation.py			- Script that produces an animation from frames to visualize synthetic rock mass models and other 3D models.
├── src_rockmass			- contains codes for either (hard rock) structural geological or rock engineering purposes
├── src_uncertainty			- contains codes for ground-related uncertainty related work
├── .gitignore
├── LICENSE.txt			- file with specifications of the applied MIT License
├── pyproject.toml			- dependency file to use with uv
├── README.md
├── uv.lock			- frozen environment specification
```



## Requirements

The environment is set up using `conda`.

To do this create an environment called `geology-tools` using the `environment.yaml` with the help of `conda`.
```bash
conda env create --file environment.yaml
```


## reservations
No guaranty is given on the flawless functionality of the codes and the repository is licensed under the "MIT license".


## Contact
Contact me via [LinkedIn](https://www.linkedin.com/in/georg-h-erharter-b514b4125/) for inquiries. 
