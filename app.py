from flask import Flask, render_template, jsonify, request
from firebase_admin import credentials, firestore, initialize_app

# Initialize Flask app
app = Flask(__name__)

# Initialize Firebase Admin SDK
cred = credentials.Certificate('i06-isabella-06-firebase-adminsdk-cshka-ff9edfeead.json') # Path to your service account key
firebase_app = initialize_app(cred)
db = firestore.client() # Get a Firestore client instance

@app.route('/')
def hello_world():
  return render_template('home.html', page_title='Home Page', content_type='dynamic')

@app.route('/facturas', methods=['GET'])
def find_facturas():
  dia_semana = request.args.get('dia_semana')
  forma_pago = request.args.get('forma_pago')

  print('dia_semana: ', dia_semana)
  print('forma_pago: ', forma_pago)

  db_collection = db.collection('Facturas')

  if forma_pago is not None:
     db_collection = db_collection.where('forma_pago', '==', forma_pago)

  if dia_semana is not None:
     db_collection = db_collection.where('dia_semana', '==', dia_semana)
  
  docs = db_collection.stream()

  results = []

  for doc in docs:
      doc_data = doc.to_dict()
      doc_data['id'] = doc.id # Include document ID
      results.append(doc_data)

  return jsonify(results), 200
  
if __name__ == '__main__':
    app.run(debug=True)
