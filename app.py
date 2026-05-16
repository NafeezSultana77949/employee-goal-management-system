from flask import Flask, render_template, request, redirect

app = Flask(__name__)

goals = []


@app.route('/')
def home():
    return render_template('login.html')


@app.route('/create-goal', methods=['GET', 'POST'])
def create_goal():

    if request.method == 'POST':

        title = request.form['title']
        description = request.form['description']
        target = request.form['target']
        weightage = int(request.form['weightage'])

        # Validation 1
        if weightage < 10:
            return "Weightage must be at least 10%"

        # Validation 2
        if len(goals) >= 8:
            return "Maximum 8 goals allowed"

        # Validation 3
        total_weightage = 0

        for goal in goals:
            total_weightage += goal['weightage']

        if total_weightage + weightage > 100:
            return "Total weightage cannot exceed 100%"

        # Save goal
        goal = {
            'title': title,
            'description': description,
            'target': target,
            'weightage': weightage
        }

        goals.append(goal)

        return f'''
        Goal Submitted Successfully!<br><br>

        <a href="/dashboard">View Dashboard</a>
        '''

    return render_template('create_goal.html')


@app.route('/dashboard')
def dashboard():

    return render_template(
        'dashboard.html',
        goals=goals
    )


@app.route('/delete-goal/<int:index>')
def delete_goal(index):

    goals.pop(index)

    return redirect('/dashboard')


if __name__ == '__main__':
    app.run(debug=True)