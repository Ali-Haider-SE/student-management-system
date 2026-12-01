from flask import Flask, request, jsonify, render_template

app = Flask(__name__)
students = []
nid = 1


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/students', methods=['GET', 'POST'])
def s():
    global nid
    if request.method == 'GET':
        return jsonify(students)
    d = request.get_json(silent=True)
    if not d or 'name' not in d or 'mark' not in d:
        return jsonify({'error': 'name and mark required'}), 400
    if not isinstance(d['name'], str) or d['name'].strip() == '':
        return jsonify({'error': 'invalid name'}), 400
    if isinstance(d['mark'], bool) or not isinstance(d['mark'], (int, float)) or d['mark'] < 0 or d['mark'] > 100:
        return jsonify({'error': 'mark must be 0-100'}), 400
    if d['mark'] >= 85:
        g = 'A'
    elif d['mark'] >= 70:
        g = 'B'
    elif d['mark'] >= 60:
        g = 'C'
    elif d['mark'] >= 50:
        g = 'D'
    else:
        g = 'F'
    st = {'id': nid, 'name': d['name'].strip(), 'mark': d['mark'], 'grade': g}
    nid += 1
    students.append(st)
    return jsonify(st), 201


@app.route('/students/<int:i>', methods=['PUT', 'DELETE'])
def s2(i):
    for st in students:
        if st['id'] == i:
            if request.method == 'DELETE':
                students.remove(st)
                return jsonify({'message': 'deleted'}), 200
            d = request.get_json(silent=True)
            if not d or 'name' not in d or 'mark' not in d:
                return jsonify({'error': 'name and mark required'}), 400
            if isinstance(d['mark'], bool) or not isinstance(d['mark'], (int, float)) or d['mark'] < 0 or d['mark'] > 100:
                return jsonify({'error': 'mark must be 0-100'}), 400
            st['name'] = d['name'].strip()
            st['mark'] = d['mark']
            if d['mark'] >= 85:
                st['grade'] = 'A'
            elif d['mark'] >= 70:
                st['grade'] = 'B'
            elif d['mark'] >= 60:
                st['grade'] = 'C'
            elif d['mark'] >= 50:
                st['grade'] = 'D'
            else:
                st['grade'] = 'F'
            return jsonify(st), 200
    return jsonify({'error': 'not found'}), 404


if __name__ == '__main__':
    app.run(debug=True)
