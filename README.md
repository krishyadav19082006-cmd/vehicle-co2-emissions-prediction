# Vehicle CO₂ Emissions Prediction

A scikit-learn regression project with a Streamlit prototype. The model estimates vehicle CO₂ emissions from engine size, cylinder count, and fuel consumption.

## Original experiment

The notebook compared linear regression, random forest, decision tree, and k-nearest neighbors on 639 vehicle records. Linear regression had the highest R² on the notebook's single 80/20 train-test split (0.985). This is a result from that experiment. A separate validation strategy would give a stronger estimate of generalization after comparing models.

## Run locally

1. Install the dependencies.
    
       python -m pip install -r requirements.txt

2. Place a CSV named FuelConsumption.csv beside the notebook. Use these numeric columns: ENGINE SIZE, CYLINDERS, FUEL CONSUMPTION, and COEMISSIONS.
3. Open [vehicle_co2_emissions.ipynb](vehicle_co2_emissions.ipynb) in Jupyter and run all cells to train the models and save best_fuel_model.pkl.
4. From the same directory, launch the app and enter vehicle characteristics.

       python -m streamlit run app.py

Use the same Python environment for training and the app. The app reads the locally generated model file.
