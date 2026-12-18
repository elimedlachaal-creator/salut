from keras.models import load_model
import numpy as np

modele = load_model('ma_machine.keras')   # ⚡ machine déjà entraînée

while True:
    s = input("Entrez un nombre (ou 'q' pour quitter) : ")
    if s.lower() == 'q':
        break
    x = float(s)
    prediction = modele.predict(np.array([x]))
    print("Prediction :", round(prediction.item(), 2))
