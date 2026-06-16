import requests
import pandas as pd
from pathlib import Path


scheme_codes = {

"HDFC_Top100":125497,

"SBI_Bluechip":119551,

"ICICI_Bluechip":120503,

"Nippon_LargeCap":118632,

"Axis_Bluechip":119092,

"Kotak_Bluechip":120841

}


OUTPUT = Path("data/raw")


for name,code in scheme_codes.items():


    url=f"https://api.mfapi.in/mf/{code}"


    response=requests.get(url)


    data=response.json()


    nav_data=data["data"]


    df=pd.DataFrame(nav_data)


    df["scheme_code"]=code


    file_name=f"{name}_nav.csv"


    df.to_csv(
        OUTPUT/file_name,
        index=False
    )


    print(name,"completed")