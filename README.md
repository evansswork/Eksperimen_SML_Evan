# Eksperimen SML Evan
Evan Suryadinata Soentanto — Online Shoppers Purchasing Intention.
Dataset source: Sakar, C. & Kastro, Y. (2018). Online Shoppers Purchasing Intention Dataset. UCI Machine Learning Repository. https://doi.org/10.24432/C5F88Q. CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
Raw CSV unchanged; preprocessing removes missing/duplicate rows, excludes PageValues, transforms duration, validates and encodes category/boolean features.
Run `python preprocessing/automate_Evan.py` from repository root or execute the notebook cells individually. GitHub Actions re-runs preprocessing on raw data/code changes or manual trigger.
