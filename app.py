from flask import Flask, render_template, request, redirect, url_for
import csv
from datetime import date

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        roll = request.form['roll']
        name = request.form['name'].upper()
        mark = request.form['mark']
        today = date.today().isoformat()

        # Check if already marked
        try:
            with open('attendance.csv', 'r') as file:
                reader = csv.reader(file)
                for row in reader:
                    if len(row) >= 4 and row[0] == roll and row[2] == today:
                        return render_template('already_exists.html', name=name, date=today)
        except FileNotFoundError:
            pass  # File not created yet

        # Append to CSV
        with open('attendance.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([roll, name, today, mark])

        return redirect(url_for('success', roll=roll, name=name, date=today, mark=mark))

    return render_template('index.html')


@app.route('/success')
def success():
    roll = request.args.get('roll')
    name = request.args.get('name')
    date_val = request.args.get('date')
    mark = request.args.get('mark')
    return render_template('success.html', roll=roll, name=name, date=date_val, mark=mark)


@app.route('/admin')
def admin():
    records = []
    try:
        with open('attendance.csv', 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 4:
                    records.append(row)
    except FileNotFoundError:
        records = []
    return render_template('admin.html', records=records)


if __name__ == '__main__':
    app.run(debug=True)


