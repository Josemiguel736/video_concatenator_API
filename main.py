from flask import Flask, jsonify, request
from concatenator import concatenator

app = Flask(__name__)

@app.route('/concatenator/', methods=['GET', 'POST'])
def main():
    input_dir= request.args.get('input_dir')
    input_duration= request.args.get('max_duration')
    print(input_dir, input_duration)
    concatenator(input_dir, input_duration)
    
    return jsonify(input_dir, input_duration)


if __name__ == '__main__':
    app.run(debug=True)