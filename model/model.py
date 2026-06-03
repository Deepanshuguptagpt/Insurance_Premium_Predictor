import pickle
import pandas as pd



#Import the ML model
with open('model/model.pkl','rb') as f:
    model = pickle.load(f)

MODEL_VERSION = "1.0.0"

class_labels = model.classes_.tolist()

def predict(user_input: dict) -> dict:
  input_df = pd.DataFrame([user_input])

  #predict the class
  predicted_class = str(model.predict(input_df)[0])

  #Get probabilties for all classes
  probabilities = model.predict_proba(input_df)[0]
  confidence = max(probabilities)

  #create mapping
  class_probs = dict(zip(class_labels, map(lambda x: round(x, 4), probabilities)))


  return {
    'predicted_category': predicted_class,
    'confidence': round(confidence, 4),
    'class_probabilities': class_probs
  }

    