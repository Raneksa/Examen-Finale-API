from fastapi import FastAPI;
from fastapi.responses import JSONResponse;

app = FastAPI();


@app.get("/ping")
def pong():
    return JSONResponse(content={"message": "pong"}, status_code=200);

@app.post("/cars")
def create_car(brand: str, model: str, year: int):
    car = {
        "brand": brand,
        "model": model,
        "characteristics": {
            "maxspeed": 200,
            "max_fuel_capacity":50
        }
    }
    return JSONResponse(content=car, status_code=201);

@app.Get("/cars/{car_id}")
def get_car(car_id: int):
    if car_id != 1:
        return JSONResponse(content={"error": "Voiture indisponible"}, status_code=404);
    car = {
        "id": car_id,
        "brand": "Lamborghini",
        "model": "Huracan",
        "characteristics": {
            "maxspeed": 350,
            "max_fuel_capacity":50 
        }
    }
    return JSONResponse(content=car, status_code=200);



