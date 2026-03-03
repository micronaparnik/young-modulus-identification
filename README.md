# Young's Modulus Identification (linear elatic model)

## Project overview
This project demonstrates a simple inverse parameter identification 
for a linear elastic material model.

synthetic tensile testing data (stress–strain curve) is generated, 
and Young’s modulus is identified by minimizing the squared error 
between model prediction and experimental data.

## Material Model
Linear elasticity:
    σ = E · ε

where:
- σ – stress
- ε – strain
- E – Young’s modulus

model assumes purely linear elastic behavior (no plasticity or temperature dependence)
data was generated using Young's modulis of structural steel (210 GPa)
valid for linear elastic regime

## Method
1. Generate synthetic stress–strain data within the linear elastic range (up to 0.2% strain).
2. Add Gaussian noise to simulate experimental uncertainty.
3. Fit Young’s modulus using least squares optimization (scipy.optimize).

## Output
The script:
- prints the true and identified Young’s modulus,
- plots synthetic data, true model, and fitted model.

## Requirements
Python 3.14

Libraries:
- numpy
- scipy
- matplotlib

Install dependencies:
    pip install -r requirements.txt

## Run
    python main.py
