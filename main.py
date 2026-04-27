from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

model = joblib.load('model (1).pkl')
scaler = joblib.load('scaler (1).pkl')

student_app = FastAPI()

class MushroomSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_type: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str


@student_app.post("/predict")
async def student_predict(student: MushroomSchema):
    student_dict = student.dict()

    cap_shape = student_dict.pop('cap_shape')
    cap_shape_1_0 = [
        1 if cap_shape == 'b' else 0,
        1 if cap_shape == 'c' else 0,
        1 if cap_shape == 'x' else 0,
        1 if cap_shape == 'f' else 0,
        1 if cap_shape == 'k' else 0,
        1 if cap_shape == 's' else 0,
    ]

    odor = student_dict.pop('odor')
    odor_1_0 = [
        1 if odor == 'a' else 0,
        1 if odor == 'l' else 0,
        1 if odor == 'c' else 0,
        1 if odor == 'y' else 0,
        1 if odor == 'f' else 0,
        1 if odor == 'm' else 0,
        1 if odor == 'n' else 0,
        1 if odor == 'p' else 0,
        1 if odor == 's' else 0,
    ]
    data = list(student_dict.values()) + cap_shape_1_0 + odor_1_0

    scaled_data = scaler.transform([data])

    pred = model.predict(scaled_data)[0]

    return {
        "poisonous": bool(pred)
    }


if __name__ == "__main__":
    uvicorn.run(student_app, host="127.0.0.1", port=8000)
