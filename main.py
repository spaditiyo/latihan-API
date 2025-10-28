# 1. Import package
from fastapi import FastAPI, HTTPException
import pandas as pd

# 2. Create FastAPI object
app = FastAPI()
# 3. Create some endpoints (GET)
'''
3.1. endpoint main
3.2. endpoint get all data
3.3. endpoint get specific data (protected)
'''
@app.get('/')
def handleMain():
    return {
        "msg": "hello hacktiv8"
    }

@app.get('/data')
def handleData():
    # handle request orang yang mau lihat data dari csv
    # 1. read data via pandas
    df = pd.read_csv('bikeshare_trips.csv').dropna()
    
    #2. kasih datanya
    #to_dict() -> harus sudah clean (tidak boleh ada data missing)
    return df.to_dict(orient='records')

@app.get('/data/{trip_id}')
def handleData(trip_id: int):
    # 1. read data via pandas
    df = pd.read_csv('bikeshare_trips.csv').dropna()

    # 2. filtering
    result = df[df.trip_id == trip_id]

    # 3. coditional cek apakah hasilnya ada atau tidak
    if len(result) == 0:
        #jika kosong< kasih error
        raise HTTPException(status_code=404, detail="data tidak ditemukan")
    
    # 4. kasih datanya
    return result.to_dict(orient='records')


