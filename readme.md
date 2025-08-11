## Seasonal Trend Decomposition Using Loess
This python flask app, takes an .xlsx file as formed in sample-data.xlsx, calculates trend companent, seasonal component and residual component of the time series data, plots and prints the result on a flask page.

Please refer to [project tracking page](https://dogansahin-git.github.io) for screenshots and details.

create virtual environment
```
python3 -m venv venv
```
activate virtual environment
```
source venv/bin/activate
```
install dependencies
```
pip install -r requirements.txt
```
run flask
```
flask --app main run
```
open a browser and give the adress 127.0.0.1:5000 to run the app
<br/>
### Adjustments
- Period variable is set to 12 for STL as the sample data is end of month value. Please adjust the **period** variable according to your data.

```
stl = STL(stl_data['value'], period=12, robust=True)
```

