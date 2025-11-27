from flask import Flask,request,jsonify
import joblib
import pandas as pd

# step1.create flask app
app=Flask(__name__)

# step3.connect post API call --> predict() function
@app.route('/predict',methods=['POST'])
def predict():

    # get json request
    feature_data=request.json
    # convert json to pandas df
    df=pd.DataFrame(feature_data)
    df=df.reindex(columns=col_names)
    # predict
    predictions=list(model.predict(df))
    
    return jsonify({'predictions':str(predictions)})

# step2.Load model and column names
if __name__=='__main__':
    model=joblib.load('final_model.pkl')
    col_names=joblib.load('col_names.pkl')

    app.run(debug=True)
