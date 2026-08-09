import random
import datetime
import time

from flask import Flask, redirect, url_for, render_template
app = Flask(__name__)

@app.route('/')
def main():
    now = datetime.datetime.now()
    target_time = now.replace(year=2026,month=8, day=14,hour=12, minute=0, second=0, microsecond=0)
    remaining = target_time - now

    totalSeconds = int(remaining.total_seconds())
    days = totalSeconds // ( 86400)
    hours = (totalSeconds % 86400) // 3600
    minutes = (totalSeconds % 3600) // 60
    seconds = totalSeconds % 60
    print(totalSeconds)
    if totalSeconds <= 0:
        return redirect(url_for('home'))

    return render_template('main.html', days=days, hours=hours, minutes=minutes, seconds=seconds)




@app.route('/main')
def home():
    random_left = random.randint(10, 80)
    random_right = random.randint(10, 80)
    return render_template('index.html', x=random_left, y=random_right)


@app.route('/forms')
def forms():
    return render_template('details.html')


if __name__ == '__main__':
    app.run(debug=True)
