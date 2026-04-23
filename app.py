
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__) 

model = pickle.load(open('final_model.pkl','rb'))

d1 = {'Comprehensive':0,'Third Party insurance':1,'Zero Dep':2,'Not Available':3,'Third Party':1}
d2 = {'Petrol':0,'Diesel':1,'CNG':2,'Electric':3}
d3 = {'Manual':0,'Automatic':1}
d4 = {'First Owner':0,'Second Owner':1,'Third Owner':2,'Fourth & Above Owner':3}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    insurance_validity = d1[request.form['insurance']]
    fuel_type = d2[request.form['fuel']]
    kms_driven = int(request.form['kms'])
    ownsership = d4[request.form['owner']]
    transmission = d3[request.form['transmission']]

    test = np.array([[insurance_validity, fuel_type, kms_driven, ownsership, transmission]])

    prediction = model.predict(test)[0]

    return render_template('index.html', prediction_text=f"Predicted Price: {prediction:.2f} Lakhs")

if __name__ == "__main__":
    app.run(port=5002)
