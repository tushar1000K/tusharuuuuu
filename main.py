from fastapi import FastAPI, HTTPException
import phonenumbers
from phonenumbers import geocoder, carrier

app = FastAPI(title="Number to Info API")

CHANNEL = "@BotMasterHubs"

@app.get("/")
def home():
    return {"message": f"Welcome to Number to Info API! Use /number/{{num}} | Channel: {CHANNEL}"}

@app.get("/number/{num}")
def get_number_info(num: str):
    try:
        number = phonenumbers.parse(num, None)
    except phonenumbers.NumberParseException:
        raise HTTPException(status_code=400, detail="Invalid phone number")
    
    location = geocoder.description_for_number(number, "en")
    phone_carrier = carrier.name_for_number(number, "en")
    
    response = {
        "status": "success",
        "Channel": CHANNEL,
        "data": {
            "mobile": num,
            "name": "",
            "address": location,
            "circle": phone_carrier
        }
    }
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("number_to_info_api:app", host="0.0.0.0", port=8000, reload=True)