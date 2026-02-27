from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['POST'])
def predict():
    # Read raw body data
    content = request.get_data(as_text=True).strip()
    
    # Determine result based on content
    if content and content[0] != '0':
        return jsonify({"result": 1})
    
    return jsonify({"result": 0})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
