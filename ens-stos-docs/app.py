import os
from flask import Flask, render_template, abort, send_from_directory

app = Flask(__name__)

# Render default / production domain override support
RENDER_EXTERNAL_URL = os.environ.get('RENDER_EXTERNAL_URL', 'https://ens-stos-docs.onrender.com')

DOC_DATA = {
    1: {
        'page_num': 1,
        'title': 'System Architecture & Project Leadership',
        'name': 'ESHAN S',
        'usn': '1VA25CS042',
        'dept': 'Computer Science & Engineering (CSE)',
        'sem': 'II Semester',
        'role': 'Project Lead & System Architect',
        'email': 'eshans.25cs@saividya.ac.in',
        'linkedin': 'https://www.linkedin.com/in/eshan-s-481b6a392',
        'photo': '/static/images/team/eshan.jpg',
        'objective': 'To enhance my knowledge and practical skills by working on innovative technology projects while contributing effectively to team-based solutions. I aspire to build intelligent systems that solve real-world problems and support my professional growth as an engineer.',
        'responsibilities': [
            'Planned and coordinated the overall ENS STOS project.',
            'Designed the 3-tier distributed system architecture.',
            'Led AI feature planning, Haversine distance engine, and module integration.',
            'Coordinated team activities and project execution.',
            'Managed innovation strategy and final project presentation.'
        ],
        'summary': 'Establishes the core system architecture of the ENS Smart Transportation Operating System. Coordinates real-time data streaming between mobile GPS hardware, Flask application servers, SQLAlchemy database ORM, and Leaflet 3D mapping UI.',
        'tech_explanation': 'Utilizes a 3-Tier Distributed Architecture (Client, Flask Application Layer, SQLAlchemy Data Storage). Telemetry payloads are ingested from Traccar client devices via HTTP GET and broadcast to connected clients via Socket.IO WebSockets at 3-second intervals. Distance and dynamic ETAs are calculated using the Haversine Great-Circle spherical formula.',
        'simple_explanation': 'The college bus continuously sends its exact GPS location to our server so students, parents, and college staff always know where the bus is without making phone calls.',
        'workflow': 'Phone GPS → Traccar Client → Flask Gateway → Socket.IO → Leaflet 3D Map → Student & Parent Apps',
        'example': 'A student standing at Yelahanka stop opens the app on their mobile phone and sees Bus #1 is exactly 1.4 km away with a 4-minute estimated arrival time.',
        'benefits': ['Eliminates long wait times at bus stops', 'Prevents students from missing buses', 'Automated emergency sirens on route deviation', 'Zero phone calls needed'],
        'faq': [
            {'q': 'Does tracking consume heavy mobile data?', 'a': 'No, Socket.IO WebSockets stream lightweight JSON telemetry payloads under 1 KB per update.'},
            {'q': 'How fast are location updates synced?', 'a': 'Vehicle position updates are broadcast to all connected mobile devices in under 3 seconds.'}
        ]
    },
    2: {
        'page_num': 2,
        'title': 'Responsive Frontend & VisionOS UI Design',
        'name': 'MANOHAR P',
        'usn': '1VA25CS076',
        'dept': 'Computer Science & Engineering (CSE)',
        'sem': 'II Semester',
        'role': 'Frontend UI/UX Developer',
        'email': 'moanoharp.25cs@saividya.ac.in',
        'linkedin': 'https://www.linkedin.com/in/manohar-p-336774385',
        'photo': '/static/images/team/manohar.jpg',
        'objective': 'To continuously improve my technical knowledge through practical learning and contribute to the development of user-friendly and innovative software solutions.',
        'responsibilities': [
            'Designed the website interface and responsive glassmorphic cards.',
            'Developed responsive mobile dashboards and bottom navigation.',
            'Improved user experience with Nothing OS typography and VisionOS UI styling.',
            'Maintained the ENS design language and theme engine.',
            'Assisted in frontend testing and interface responsiveness improvements.'
        ],
        'summary': 'Focuses on visual presentation, modern UI design, and responsive user experience. Incorporates Nothing OS typography, Apple VisionOS glassmorphism, dynamic dark/light themes, and custom Leaflet map overlays.',
        'tech_explanation': 'Built using CSS3 Glassmorphism (backdrop-filter: blur), Bootstrap 5 Grid System, and Leaflet.js map tile rendering engine supporting CARTO Dark Voyager, Esri Satellite, and OpenStreetMap. Features a full-screen mobile spread mode (.full-mobile-spread) that expands the map to 100vw x 100vh and triggers map.invalidateSize().',
        'simple_explanation': 'The screen is designed to look like a modern smartphone app with dark glass cards so it is super easy and clean to read even under direct sunlight.',
        'workflow': 'Mobile User → Tap "Spread Map" → 100vh Edge-to-Edge Canvas → Floating Route Legend → Tap Route Badge → Focus Route Path',
        'example': 'A parent taps "Route 3 Green" on their phone screen and the map smoothly zooms in to display Bus #3 moving over Hebbal Flyover.',
        'benefits': ['Instant visual clarity across all devices', 'Smooth 60fps animations', 'Edge-to-edge mobile viewing', 'Zero page reloads during GPS motion'],
        'faq': [
            {'q': 'Can the map be viewed in full screen on small mobile phones?', 'a': 'Yes, tapping "Spread Map" instantly expands the map canvas to 100% of your screen.'},
            {'q': 'How do I zoom directly into a specific bus route?', 'a': 'Tap any color badge in the top-right ROUTE KEY panel to automatically focus on that route.'}
        ]
    },
    3: {
        'page_num': 3,
        'title': 'Backend REST APIs & Database Engineering',
        'name': 'ARJUN K V',
        'usn': '1VA25CS014',
        'dept': 'Computer Science & Engineering (CSE)',
        'sem': 'II Semester',
        'role': 'Backend & Database Developer',
        'email': 'arjunkv.25cs@saividya.ac.in',
        'linkedin': 'https://www.linkedin.com/in/arjun-kv-7b4a95373',
        'photo': '/static/images/team/arjun.jpg',
        'objective': 'To gain practical experience in software development by contributing to innovative projects while improving my problem-solving abilities and teamwork skills.',
        'responsibilities': [
            'Designed and managed the SQLAlchemy relational database schemas.',
            'Assisted in backend REST API endpoint development.',
            'Implemented authentication security and role-based access control (RBAC).',
            'Integrated data communication between system modules.',
            'Engineered digital payment receipt generation and email dispatch.'
        ],
        'summary': 'Covers server-side data processing, user authentication, role management, fee payment record verification, and database relational integrity across students, parents, drivers, and administrators.',
        'tech_explanation': 'Managed via SQLAlchemy ORM (User, Bus, Route, StudentPayment, Attendance, Notification). Implements Flask-Login cookie session management and Werkzeug salted password hashing. Includes pre-deletion foreign key cleanup hooks to prevent database disassociation crashes when deleting user records.',
        'simple_explanation': 'The secure central vault that safely stores student accounts, bus fee receipts, and attendance logs while making sure no unauthorized person can tamper with records.',
        'workflow': 'Student/Parent Fee Payment → Backend Validation → DB Record Creation → Receipt ENS-REC-2026-XXXXXX → Instant Dual Email Dispatch',
        'example': 'When a parent pays the monthly bus fee via PhonePe UPI, the server instantly generates an official tax invoice PDF and emails it to the parent.',
        'benefits': ['100% database integrity', 'Automated audit trail logging', 'Secure role-based permissions', 'Automated email tax receipts'],
        'faq': [
            {'q': 'What happens if a driver account is deleted?', 'a': 'The backend safely unlinks the driver from the bus without crashing the database or deleting history.'},
            {'q': 'Are passwords stored safely?', 'a': 'Yes, all passwords are salted and hashed using Bcrypt encryption before saving to the database.'}
        ]
    },
    4: {
        'page_num': 4,
        'title': 'IoT Telemetry & Hardware Integration',
        'name': 'PRADEEP KUMAR GORAI',
        'usn': '1VA25CI079',
        'dept': 'Artificial Intelligence & Machine Learning (AIML)',
        'sem': 'II Semester',
        'role': 'IoT & Embedded Systems Engineer',
        'email': 'pradeepkumargorai.25aiml@saividya.ac.in',
        'linkedin': 'https://www.linkedin.com/in/pradeep-kumar-gorai-a4b248371',
        'photo': '/static/images/team/pradeep.jpg',
        'objective': 'To build a strong foundation in intelligent technologies by participating in practical projects and contributing innovative ideas for solving real-world challenges.',
        'responsibilities': [
            'Integrated Traccar mobile GPS client protocol into Flask backend.',
            'Worked on IoT hardware concepts including UWB RFID readers.',
            'Supported geofence boundary monitoring and route corridor detection.',
            'Engineered OBD-II vehicle diagnostic sensor communication.',
            'Participated in hardware device field testing and telemetry validation.'
        ],
        'summary': 'Connects physical hardware sensors on college buses to the digital cloud platform, enabling real-time GPS telemetry, contactless student attendance scanning, and vehicle diagnostics.',
        'tech_explanation': 'Features Traccar client ingestion endpoint /tracking/traccar/update parsing id, lat, lon, speed (converted from knots to km/h), and bearing. Incorporates Ultra-Wideband (UWB) card readers for sub-meter boarding verification and OBD-II CAN-bus telemetry parsing.',
        'simple_explanation': 'A small GPS app on the driver\'s phone automatically tracks the bus speed and location every few seconds so everyone stays updated.',
        'workflow': 'Driver Phone GPS → Traccar Client HTTP GET → Flask Ingestion Endpoint → Speed Conversion → Socket.IO Live Map Broadcast',
        'example': 'As Bus #4 moves down Doddaballapur Main Road at 45 km/h, the phone GPS automatically sends its speed and coordinates to the server.',
        'benefits': ['Works on any standard mobile smartphone', 'Zero expensive proprietary hardware required', 'Sub-meter attendance verification', 'Real-time vehicle diagnostics'],
        'faq': [
            {'q': 'What happens if mobile network connection drops?', 'a': 'Telemetry buffers locally on the mobile phone and auto-syncs when connection is restored.'},
            {'q': 'Is special GPS hardware mandatory?', 'a': 'No, drivers can simply run the free Traccar Client app on their Android or iOS smartphone.'}
        ]
    },
    5: {
        'page_num': 5,
        'title': 'Quality Assurance, Testing & AI Safety Guardians',
        'name': 'PARAMESH U R',
        'usn': '1VA25CI078',
        'dept': 'Artificial Intelligence & Machine Learning (AIML)',
        'sem': 'II Semester',
        'role': 'Testing, Documentation & QA Engineer',
        'email': 'parameshur.25aiml@saividya.ac.in',
        'linkedin': 'https://www.linkedin.com/in/paramesh-ur-7b4a95375',
        'photo': '/static/images/team/paramesh.jpg',
        'objective': 'To improve my knowledge and professional skills through practical project development while contributing to quality assurance and documentation activities.',
        'responsibilities': [
            'Conducted comprehensive software testing and UI responsiveness validation.',
            'Tested AI Safety Guardian emergency SOS alert sirens.',
            'Evaluated AI Route Deviation detection and geofence alarms.',
            'Prepared technical documentation and user manuals.',
            'Supported system deployment and multi-device QA validation.'
        ],
        'summary': 'Focuses on software quality assurance, multi-browser compatibility testing, AI-driven emergency SOS siren systems, AI driver fatigue detection, and route deviation alert engines.',
        'tech_explanation': 'Evaluates real-time bus lat/lng coordinates against geofenced route corridors. Triggers visual and acoustic emergency sirens on admin and parent dashboards if boundary > 500m. Includes AI SOS Guardian capturing location, audio/camera clips, and dispatching multi-channel alerts.',
        'simple_explanation': 'If a bus takes a wrong route or if an emergency happens, the system automatically sounds an alarm and sends emergency alerts to parents and college officers.',
        'workflow': 'SOS Button Pressed / Off-Route → Capture Location & Camera/Audio → AI Classification → Sound Acoustic Siren → Notify Parent, Driver & Admin Consoles',
        'example': 'If a bus strays off Doddaballapur Main Road, an emergency red alert pops up on the admin console and sounds an alarm siren.',
        'benefits': ['Immediate emergency response', 'Continuous safety monitoring', 'Multi-channel notifications', 'Zero single points of failure'],
        'faq': [
            {'q': 'Can false emergency alarms be cancelled?', 'a': 'Yes, drivers or admins can verify and clear alerts directly from the safety console.'},
            {'q': 'Does the acoustic siren work on mobile browsers?', 'a': 'Yes, Web Audio API sounds an audible alarm tone on mobile phones when an emergency occurs.'}
        ]
    }
}

@app.route('/')
def home():
    return render_template('interactive_doc.html', data={'title': 'Master Project Documentation', 'page_num': 6}, all_data=DOC_DATA, is_master=True)

@app.route('/doc/page/<int:page_num>')
def view_page_doc(page_num):
    page_data = DOC_DATA.get(page_num, DOC_DATA[1])
    return render_template('interactive_doc.html', data=page_data, is_master=False)

@app.route('/doc/complete-project')
def view_complete_project():
    return render_template('interactive_doc.html', data={'title': 'Master Project Documentation', 'page_num': 6}, all_data=DOC_DATA, is_master=True)

@app.route('/download-pdf')
def download_pdf():
    return send_from_directory('.', 'ENS_STOS_Printable_Project_Documentation.pdf', as_attachment=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
