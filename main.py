from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'freshar_academy_secret_key'

# School information
school_info = {
    'name': 'Freshar Academy',
    'tagline': 'Nurturing Young Minds for a Bright Future',
    'description': 'A premier nursery and lower primary school offering quality education under the Kenyan CBC curriculum.',
    'address': 'Nakuru, Kenya',
    'phone': '+254 700 000 000',
    'email': 'info@fresharacademy.co.ke',
    'established': '2015'
}

# Subjects taught
subjects = {
    'nursery': [
        'Language Activities',
        'Mathematical Activities', 
        'Environmental Activities',
        'Psychomotor and Creative Activities',
        'Religious Education Activities'
    ],
    'lower_primary': [
        'Literacy',
        'Kiswahili Language Activities',
        'English Language Activities',
        'Mathematical Activities',
        'Environmental Activities',
        'Hygiene and Nutrition Activities',
        'Religious Education Activities',
        'Movement and Creative Activities'
    ]
}

# Fee structure
fee_structure = {
    'nursery': {
        'pp1': 25000,
        'pp2': 25000
    },
    'lower_primary': {
        'grade1': 30000,
        'grade2': 30000,
        'grade3': 30000
    }
}

@app.route('/')
def home():
    return render_template('index.html', school=school_info)

@app.route('/about')
def about():
    return render_template('about.html', school=school_info)

@app.route('/curriculum')
def curriculum():
    return render_template('curriculum.html', subjects=subjects, school=school_info)

@app.route('/fees')
def fees():
    return render_template('fees.html', fees=fee_structure, school=school_info)

@app.route('/contact')
def contact():
    return render_template('contact.html', school=school_info)

@app.route('/admission')
def admission():
    return render_template('admission.html', school=school_info)

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone')
    message = request.form.get('message')
    
    # Here you would typically save to database or send email
    flash('Thank you for your message! We will get back to you soon.', 'success')
    return redirect(url_for('contact'))

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    os.makedirs('static/images', exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
