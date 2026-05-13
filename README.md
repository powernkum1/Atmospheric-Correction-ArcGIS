# Atmospheric Correction Model in ArcGIS

## Overview

This project focuses on automating atmospheric correction for satellite raster imagery during preprocessing in remote sensing workflows. The project was developed in ArcGIS using Python and arcpy to replicate and automate atmospheric correction techniques similar to the AtmosC model available in Idrisi image processing software.

Atmospheric correction is important because it removes atmospheric noise such as haze, absorption, and scattering caused by atmospheric particles before image analysis is performed.

The project was completed as part of a three-member team:

- Michael Preko Nkum
- Zhen Yuan
- Xiaoyang Kong

The implementation demonstrated a very high correlation between the ArcGIS-generated outputs and the original Idrisi atmospheric correction model through regression analysis.

---

# Project Features

- Automated atmospheric correction workflow
- Metadata-driven raster preprocessing
- Automatic parameter extraction from Landsat metadata
- Multiple atmospheric correction models
- ArcGIS integration using Python and arcpy
- Reduced human error through automation
- Regression validation against Idrisi outputs

---

# Supported Atmospheric Correction Models

## 1. Apparent Reflectance Model (ARM)

Converts Digital Number (DN) values into approximate reflectance assuming minimal atmospheric interference.

## 2. Dark Object Subtraction (DOS)

Assumes haze is uniformly distributed across the image and removes atmospheric haze effects.

## 3. Cos(t) Model

Improves upon DOS by including atmospheric transmittance and solar zenith angle calculations.

---

# Technologies Used

- Python
- ArcGIS
- arcpy
- NumPy
- Remote Sensing techniques
- Raster image processing

---

# Current Repository Structure

```text
Atmospheric-Correction-ArcGIS/
│
├── README.md
├── requirements.txt
│
├── src/
│   └── Final project code.py
│
├── data/
│   ├── 1111.txt
│   ├── Idrisi32.log
│   ├── LT51340361992216BJC01_MTL.txt
│   ├── STUDYAREA1992216BJC01_B1.RDC
│   ├── STUDYAREA1992216BJC01_B1.rst
│   ├── STUDYAREA1992216BJC01_B1.rst.aux.xml
│   └── STUDYAREA1992216BJC01_B1.rst.ovr
│
└── docs_results_images/
    ├── Picture1.png
    ├── Picture2.png
    ├── Picture3.png
    ├── Picture4.png
    ├── Picture5.png
    ├── Picture6.png
    ├── Picture7.png
    ├── Picture8.png
    ├── Picture9.png
    ├── Picture10.png
    ├── Picture11.png
    └── Picture12.png
```

---

# Folder Descriptions

## src/

Contains the main Python implementation for the atmospheric correction workflow.

### Main File
- `Final project code.py`
  - Core atmospheric correction logic
  - Metadata extraction
  - Raster processing
  - ARM, DOS, and Cos(t) implementations

---

## data/

Contains sample datasets and metadata used during testing and validation.

### Included Files

- `LT51340361992216BJC01_MTL.txt`
  - Landsat metadata file used for parameter extraction

- Raster-related files:
  - `.rst`
  - `.RDC`
  - `.ovr`
  - `.aux.xml`

These contain raster image information and supporting metadata required during ArcGIS processing.

---

## docs_results_images/

Contains project documentation screenshots, workflow diagrams, regression plots, interface screenshots, and implementation visuals.

Examples include:

- Atmospheric correction models
- Workflow diagrams
- User interface screenshots
- Code screenshots
- Regression analysis outputs
- Validation results

---

# Workflow Summary

1. Read Landsat metadata file
2. Extract gains, offsets, and sun elevation values
3. Load solar spectral irradiance values
4. Convert DN values to radiance
5. Apply selected atmospheric correction model
6. Convert processed arrays back into raster format
7. Validate outputs using regression analysis

---

# Regression Validation

The ArcGIS atmospheric correction outputs were compared against Idrisi outputs using regression analysis.

Results showed:

- Very high correlation
- Near-zero intercepts
- Slopes approximately equal to 1

This confirmed that the ArcGIS implementation successfully reproduced the Idrisi atmospheric correction results.

---

# Applications

This project can be useful for:

- GIS Analysts
- Remote Sensing Analysts
- Environmental Scientists
- Researchers
- Students learning GIS automation
- Raster preprocessing workflows

---

# Limitations

- Currently supports only Landsat imagery
- Full atmospheric correction model was not implemented
- Processing time increases with larger raster datasets
- Limited output raster format support

---

# Future Improvements

- Support for additional satellite sensors
- Optimization for large raster datasets
- Automatic histogram generation
- Improved visualization tools
- GUI enhancements
- Full atmospheric correction implementation

---

# Suggested Future Repository Improvements

You may later add:

- Separate Python modules for ARM/DOS/Cos(t)
- requirements.txt dependencies
- Example outputs folder
- Jupyter notebooks
- ArcGIS toolbox files
- Additional sample imagery

---

# Authors

- Michael Preko Nkum
- Zhen Yuan
- Xiaoyang Kong

---

# References

- Chander, G., Markham, B. L., & Helder, D. L. (2009). Summary of current radiometric calibration coefficients for Landsat MSS, TM, ETM+, and EO-1 ALI sensors.
- Chavez, P. S. (1996). Image-Based Atmospheric Corrections – Revisited and Improved.

---

# Acknowledgements

Special thanks to the instructors and reviewers for their guidance, project feedback, and support throughout the development of this project.
