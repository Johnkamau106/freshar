# Freshar Academy School Website

A modern, responsive school website for Freshar Academy showcasing nursery and lower primary education under the Kenyan CBC curriculum.

## Features

- **Modern Design**: Beautiful, responsive design with Bootstrap 5
- **School Information**: Comprehensive information about the school
- **Curriculum Details**: Detailed CBC curriculum information for nursery and lower primary
- **Fee Structure**: Transparent fee structure with M-Pesa payment instructions
- **Admission Process**: Complete admission requirements and application form
- **Contact Information**: Multiple ways to get in touch with the school
- **Mobile Responsive**: Works perfectly on all devices

## Pages

1. **Home** - School overview and key features
2. **About** - School history, mission, vision, and values
3. **Curriculum** - CBC curriculum details for all levels
4. **Fees** - Fee structure and M-Pesa payment methods
5. **Admission** - Admission requirements and application form
6. **Contact** - Contact information and contact form

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Bootstrap 5
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Poppins)

## Installation and Setup

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project files**

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python main.py
   ```

4. **Access the website**
   - Open your web browser
   - Go to: `http://localhost:5000`

## Project Structure

```
website/
├── main.py                 # Flask application
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── about.html         # About page
│   ├── curriculum.html    # Curriculum page
│   ├── fees.html          # Fees page
│   ├── admission.html     # Admission page
│   └── contact.html       # Contact page
└── static/                # Static files (CSS, JS, images)
    ├── css/
    ├── js/
    └── images/
```

## Customization

### School Information
Edit the school information in `main.py`:
```python
school_info = {
    'name': 'Freshar Academy',
    'tagline': 'Nurturing Young Minds for a Bright Future',
    'description': 'A premier nursery and lower primary school...',
    'address': 'Nairobi, Kenya',
    'phone': '+254 700 000 000',
    'email': 'info@fresharacademy.co.ke',
    'established': '2020'
}
```

### Fee Structure
Update the fee structure in `main.py`:
```python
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
```

### M-Pesa Business Number
Update the M-Pesa business number in `templates/fees.html`:
```html
<p class="text-muted mb-0">Use: <strong>123456</strong></p>
```

## Features for Parents

### M-Pesa Payment Instructions
The website includes step-by-step M-Pesa payment instructions:
1. Dial *334#
2. Select "Pay Bill"
3. Enter Business Number: 123456
4. Enter Account Number (student's admission number)
5. Enter Amount
6. Confirm with PIN

### Admission Requirements
- Age requirements for each class level
- Required documents
- Application process
- Online application form

### Curriculum Information
- CBC curriculum details
- Subject breakdown for nursery and lower primary
- Learning approach and assessment methods

## Deployment

### Local Development
For local development, the website runs on `http://localhost:5000`

### Production Deployment
For production deployment, consider:
- Using a production WSGI server like Gunicorn
- Setting up a reverse proxy with Nginx
- Using environment variables for configuration
- Setting up SSL certificates for HTTPS

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

## Contact Form

The contact form is functional and will display a success message when submitted. In a production environment, you would want to:
- Connect it to an email service
- Store submissions in a database
- Add spam protection

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers

## License

This project is created for Freshar Academy. All rights reserved.

## Support

For technical support or questions about the website, please contact the development team.

---

**Freshar Academy** - Nurturing Young Minds for a Bright Future 