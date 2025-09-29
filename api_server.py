from flask import Flask, jsonify, request
import orbital_calculator
import data_loader

app = Flask(__name__)

@app.route('/api/stars', methods=['GET'])
def get_stars():
    # Load star data (you will replace this with a real data path)
    star_data = data_loader.load_astronomical_data('star_data.csv')
    return jsonify(star_data.to_dict(orient='records'))

@app.route('/api/orbital-path', methods=['POST'])
def get_orbital_path():
    data = request.get_json()
    star_positions = data.get('positions', [])
    if not star_positions:
        return jsonify({'error': 'No star positions provided'}), 400

    orbital_paths = orbital_calculator.calculate_orbital_paths(star_positions)
    return jsonify({'orbital_paths': orbital_paths.tolist()})

if __name__ == '__main__':
    app.run(debug=True)