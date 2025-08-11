from flask import Flask, request, render_template
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL

app = Flask(__name__)

@app.route('/')
def start_page(name=None):
    return render_template('start_page.html')

def read_excel_file(file):
    
    file.save(file.filename)
    data = pd.read_excel(file)

    return data

def set_array_values(data):

    array_values = []
    for i in range(len(data)):

        array_values.append(float(data['value'].iloc[i]))

    return array_values

def set_array_time(data):

    array_time = []
    for i in range(len(data)):

        array_time.append(data['date'].iloc[i])

    return array_time


@app.post('/view')
def view():

    file = request.files['file']
    data = read_excel_file(file)

    array_time = set_array_time(data)
    array_values = set_array_values(data)

    zip_data = list(zip(array_time, array_values))
    stl_data = pd.DataFrame(zip_data, columns=["date", "value"])

    stl = STL(stl_data['value'], period=12, robust=True)
    result = stl.fit()

    array_trend = result.trend.tolist()
    array_seasonal = result.seasonal.tolist()
    array_resid = result.resid.tolist()

    #for the residual table
    residual_table = list(zip(array_time, array_resid))


    return render_template('start_page.html', labels=array_time, values=array_values, trend=array_trend, seasonal=array_seasonal, resid=array_resid, residual_table=residual_table)



if __name__ == '__main__':
    app.run(debug=True)

