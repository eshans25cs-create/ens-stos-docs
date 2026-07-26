import os
import qrcode
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_pdf_doc():
    os.makedirs('static/qr_codes', exist_ok=True)
    
    # PERMANENT Render Production URL
    base_url = 'https://ens-stos-docs.onrender.com'

    # Generate QR codes for Render Host
    for p in range(1, 7):
        qr = qrcode.QRCode(version=1, box_size=8, border=2)
        qr.add_data(f'{base_url}/doc/page/{p}')
        qr.make(fit=True)
        img = qr.make_image(fill_color='#060913', back_color='white')
        img.save(f'static/qr_codes/qr_page_{p}.png')

    # Final Complete Project QR
    qr = qrcode.QRCode(version=1, box_size=10, border=2)
    qr.add_data(f'{base_url}/doc/complete-project')
    qr.make(fit=True)
    img = qr.make_image(fill_color='#00f2fe', back_color='#060913')
    img.save('static/qr_codes/qr_complete_project.png')

    pdf_path = 'ENS_STOS_Printable_Project_Documentation.pdf'
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=28,
        rightMargin=28,
        topMargin=24,
        bottomMargin=24
    )

    styles = getSampleStyleSheet()

    # Custom Color Palette
    c_primary = colors.HexColor('#00f2fe')
    c_dark = colors.HexColor('#060913')
    c_card_bg = colors.HexColor('#f8fafc')
    c_text = colors.HexColor('#0f172a')

    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=c_dark,
        spaceAfter=2
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11.5,
        textColor=colors.HexColor('#0284c7'),
        spaceAfter=4
    )

    h2_style = ParagraphStyle(
        'SectionH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=c_dark,
        spaceBefore=5,
        spaceAfter=3
    )

    body_style = ParagraphStyle(
        'DocBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.2,
        textColor=c_text
    )

    story = []

    def make_header_top_right_qr(title, subtitle, page_num, qr_path):
        header_data = [
            [
                Paragraph(f"<b>{title.upper()}</b>", title_style),
                Image(qr_path, width=58, height=58)
            ],
            [
                Paragraph(subtitle, subtitle_style),
                Paragraph(f"<font color='#0284c7'><b>SCAN FOR PAGE {page_num} INTERACTIVE DEMO</b></font>", ParagraphStyle('QRLbl', fontName='Helvetica-Bold', fontSize=5.5, leading=7, alignment=1))
            ]
        ]
        t = Table(header_data, colWidths=[430, 105])
        t.setStyle(TableStyle([
            ('VALIGN', (0,0), (0,-1), 'TOP'),
            ('VALIGN', (1,0), (1,-1), 'TOP'),
            ('ALIGN', (1,0), (1,-1), 'RIGHT'),
            ('PADDING', (0,0), (-1,-1), 0),
        ]))
        return t

    # ==========================================
    # PAGE 1: ESHAN S - PROJECT LEAD & ARCHITECT
    # ==========================================
    story.append(make_header_top_right_qr("ENS STOS — System Architecture & Leadership", "Curriculum Vitae & Module Specification | Page 1 of 6", 1, "static/qr_codes/qr_page_1.png"))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=4, spaceAfter=6))

    cv1_text = """<b>NAME:</b> ESHAN S &nbsp;|&nbsp; <b>USN:</b> 1VA25CS042 &nbsp;|&nbsp; <b>DEPARTMENT:</b> Computer Science & Engineering (CSE)<br/>
<b>EMAIL:</b> eshans.25cs@saividya.ac.in &nbsp;|&nbsp; <b>ROLE:</b> Project Lead & System Architect<br/>
<b>LINKEDIN:</b> <font color='#0284c7'><u>https://www.linkedin.com/in/eshan-s-481b6a392</u></font><br/>
<b>CAREER OBJECTIVE:</b> Build intelligent real-world engineering systems that solve institutional transport challenges and enhance safety."""
    
    t_cv1 = Table([[Paragraph(cv1_text, body_style)]], colWidths=[535])
    t_cv1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cv1)
    story.append(Spacer(1, 6))

    p1_summary = """<b>1. Page Summary:</b><br/>
This module establishes the core system architecture of the ENS Smart Transportation Operating System. It coordinates data flow between live GPS hardware, Flask application servers, SQLAlchemy databases, and multi-role user dashboards."""

    p1_tech = """<b>2. Technical Explanation (For Engineers):</b><br/>
• <b>Architecture:</b> 3-Tier Client-Server model with Flask REST APIs and Socket.IO WebSocket gateway.<br/>
• <b>Core Modules:</b> Real-time GPS Ingestion, Haversine Distance Engine, Role-Based Access Control (RBAC).<br/>
• <b>Algorithms:</b> Haversine Great-Circle spherical trigonometry for high-precision distance and ETA predictions."""

    p1_simple = """<b>3. Simple Explanation (Common Person):</b><br/>
The bus continuously sends its exact GPS location so students, parents, and college staff always know where the bus is without making phone calls."""

    p1_flow = """<b>4. Workflow Diagram & Real-Life Example:</b><br/>
<i>Phone GPS → Traccar Client → Flask Gateway → Socket.IO → Leaflet Map → Student/Parent Dashboard</i><br/>
<b>Example:</b> A student standing at Yelahanka stop opens their phone and sees Bus #1 is exactly 1.4 km away with a 4-minute ETA."""

    p1_benefits = """<b>5. Benefits & FAQ:</b><br/>
• <b>Benefits:</b> Eliminates long wait times, prevents bus missing, automated SOS emergency response.<br/>
• <b>FAQ:</b> <i>Does tracking consume heavy mobile data?</i> No, Socket.IO WebSockets stream lightweight JSON telemetry payloads (sub-1KB per update)."""

    t_p1 = Table([
        [Paragraph(p1_summary, body_style)],
        [Paragraph(p1_tech, body_style)],
        [Paragraph(p1_simple, body_style)],
        [Paragraph(p1_flow, body_style)],
        [Paragraph(p1_benefits, body_style)]
    ], colWidths=[535])
    t_p1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#cbd5e1'))
    ]))
    story.append(t_p1)
    story.append(PageBreak())

    # ==========================================
    # PAGE 2: MANOHAR P - FRONTEND UI/UX
    # ==========================================
    story.append(make_header_top_right_qr("ENS STOS — Responsive Frontend & VisionOS UI", "Curriculum Vitae & Module Specification | Page 2 of 6", 2, "static/qr_codes/qr_page_2.png"))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=4, spaceAfter=6))

    cv2_text = """<b>NAME:</b> MANOHAR P &nbsp;|&nbsp; <b>USN:</b> 1VA25CS076 &nbsp;|&nbsp; <b>DEPARTMENT:</b> Computer Science & Engineering (CSE)<br/>
<b>EMAIL:</b> moanoharp.25cs@saividya.ac.in &nbsp;|&nbsp; <b>ROLE:</b> Frontend UI/UX Developer<br/>
<b>LINKEDIN:</b> <font color='#0284c7'><u>https://www.linkedin.com/in/manohar-p-336774385</u></font><br/>
<b>RESPONSIBILITIES:</b> Designed glassmorphic web dashboards, Leaflet 3D maps, VisionOS minimal UI, and responsive mobile layouts."""

    t_cv2 = Table([[Paragraph(cv2_text, body_style)]], colWidths=[535])
    t_cv2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cv2)
    story.append(Spacer(1, 6))

    p2_summary = """<b>1. Page Summary:</b><br/>
Focuses on the visual presentation and user experience design system. Incorporates Nothing OS typography, Apple VisionOS glassmorphism, dynamic dark/light themes, and custom Leaflet map overlays."""

    p2_tech = """<b>2. Technical Explanation (For Engineers):</b><br/>
• <b>Styling Stack:</b> CSS3 Glassmorphism (`backdrop-filter: blur()`), Custom CSS Variables, Bootstrap 5 Grid.<br/>
• <b>Mapping Layer:</b> Leaflet.js rendering engine supporting CARTO Dark Voyager, Esri Satellite, and OpenStreetMap.<br/>
• <b>Mobile Optimization:</b> Full-screen map spread engine (`.full-mobile-spread`) with `map.invalidateSize()` auto-fit."""

    p2_simple = """<b>3. Simple Explanation (Common Person):</b><br/>
The screen is designed to look like a modern smartphone app with dark glass cards so it is super easy and clean to read even under direct sunlight."""

    p2_flow = """<b>4. UI Workflow & Practical Use Case:</b><br/>
<i>Mobile User → Tap "Spread Map" → 100vh Full Screen Canvas → Floating Route Legend → Tap Route Badge → Focus Route Path</i><br/>
<b>Example:</b> A parent taps "Route 3 Green" on their phone screen and the map smoothly zooms in to display Bus #3 on Hebbal Flyover."""

    p2_benefits = """<b>5. Benefits & FAQ:</b><br/>
• <b>Benefits:</b> Instant visual feedback, zero clutter, zero page reloads during GPS motion.<br/>
• <b>FAQ:</b> <i>Can the map be viewed in full screen on small mobile phones?</i> Yes, tapping "Spread Map" expands the canvas to 100% viewport width and height."""

    t_p2 = Table([
        [Paragraph(p2_summary, body_style)],
        [Paragraph(p2_tech, body_style)],
        [Paragraph(p2_simple, body_style)],
        [Paragraph(p2_flow, body_style)],
        [Paragraph(p2_benefits, body_style)]
    ], colWidths=[535])
    t_p2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#cbd5e1'))
    ]))
    story.append(t_p2)
    story.append(PageBreak())

    # ==========================================
    # PAGE 3: ARJUN K V - BACKEND & DATABASE
    # ==========================================
    story.append(make_header_top_right_qr("ENS STOS — Backend REST Engine & Database ORM", "Curriculum Vitae & Module Specification | Page 3 of 6", 3, "static/qr_codes/qr_page_3.png"))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=4, spaceAfter=6))

    cv3_text = """<b>NAME:</b> ARJUN K V &nbsp;|&nbsp; <b>USN:</b> 1VA25CS014 &nbsp;|&nbsp; <b>DEPARTMENT:</b> Computer Science & Engineering (CSE)<br/>
<b>EMAIL:</b> arjunkv.25cs@saividya.ac.in &nbsp;|&nbsp; <b>ROLE:</b> Backend & Database Developer<br/>
<b>LINKEDIN:</b> <font color='#0284c7'><u>https://www.linkedin.com/in/arjun-kv-7b4a95373</u></font><br/>
<b>RESPONSIBILITIES:</b> Engineered SQLAlchemy database schemas, REST APIs, authentication security, and digital payment receipt generation."""

    t_cv3 = Table([[Paragraph(cv3_text, body_style)]], colWidths=[535])
    t_cv3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cv3)
    story.append(Spacer(1, 6))

    p3_summary = """<b>1. Page Summary:</b><br/>
Covers server-side data processing, user authentication, fee payment record verification, and database relational integrity across students, parents, drivers, and administrators."""

    p3_tech = """<b>2. Technical Explanation (For Engineers):</b><br/>
• <b>ORM Layer:</b> SQLAlchemy ORM managing `User`, `Bus`, `Route`, `StudentPayment`, `Attendance`, and `Notification`.<br/>
• <b>Authentication:</b> Flask-Login sessions with Werkzeug salted password hashing.<br/>
• <b>Cascading Safety:</b> Pre-deletion foreign key cleanup disassociating child records before user deletion."""

    p3_simple = """<b>3. Simple Explanation (Common Person):</b><br/>
The secure central vault that safely stores student accounts, bus fee receipts, and attendance logs while making sure no unauthorized person can tamper with records."""

    p3_flow = """<b>4. Backend Workflow & Practical Example:</b><br/>
<i>Fee Payment Submission → Database Record Verification → Receipt Sequence ENS-REC-2026-XXXXXX → Instant Dual Email Receipt Dispatch</i><br/>
<b>Example:</b> When a parent pays the monthly bus fee, the backend generates an official tax invoice PDF and sends it directly to the parent's email address."""

    p3_benefits = """<b>5. Benefits & FAQ:</b><br/>
• <b>Benefits:</b> 100% data integrity, automated audit logging, secure role-based permissions.<br/>
• <b>FAQ:</b> <i>What happens if a driver account is deleted?</i> The system cleanly unassigns the driver from the bus without crashing the database."""

    t_p3 = Table([
        [Paragraph(p3_summary, body_style)],
        [Paragraph(p3_tech, body_style)],
        [Paragraph(p3_simple, body_style)],
        [Paragraph(p3_flow, body_style)],
        [Paragraph(p3_benefits, body_style)]
    ], colWidths=[535])
    t_p3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#cbd5e1'))
    ]))
    story.append(t_p3)
    story.append(PageBreak())

    # ==========================================
    # PAGE 4: PRADEEP KUMAR GORAI - IOT & EMBEDDED
    # ==========================================
    story.append(make_header_top_right_qr("ENS STOS — IoT Telemetry & Hardware Integration", "Curriculum Vitae & Module Specification | Page 4 of 6", 4, "static/qr_codes/qr_page_4.png"))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=4, spaceAfter=6))

    cv4_text = """<b>NAME:</b> PRADEEP KUMAR GORAI &nbsp;|&nbsp; <b>USN:</b> 1VA25CI079 &nbsp;|&nbsp; <b>DEPARTMENT:</b> Artificial Intelligence & ML (AIML)<br/>
<b>EMAIL:</b> pradeepkumargorai.25aiml@saividya.ac.in &nbsp;|&nbsp; <b>ROLE:</b> IoT & Embedded Systems Engineer<br/>
<b>LINKEDIN:</b> <font color='#0284c7'><u>https://www.linkedin.com/in/pradeep-kumar-gorai-a4b248371</u></font><br/>
<b>RESPONSIBILITIES:</b> Integrated Traccar GPS protocol, UWB smart card attendance readers, OBD-II vehicle diagnostic sensors, and geofencing."""

    t_cv4 = Table([[Paragraph(cv4_text, body_style)]], colWidths=[535])
    t_cv4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cv4)
    story.append(Spacer(1, 6))

    p4_summary = """<b>1. Page Summary:</b><br/>
Details the physical hardware integrations connecting physical buses to the digital cloud platform, including mobile GPS client applications, UWB contactless RFID cards, and engine sensors."""

    p4_tech = """<b>2. Technical Explanation (For Engineers):</b><br/>
• <b>Traccar Protocol Ingestion:</b> Endpoint `/tracking/traccar/update` parsing `id`, `lat`, `lon`, `speed` (converted from knots to km/h), and `bearing`.<br/>
• <b>Hardware Sensors:</b> Ultra-Wideband (UWB) card readers for sub-meter boarding verification and OBD-II CAN-bus telemetry.<br/>
• <b>Auto-Configuration:</b> Driver dashboard script auto-populates `window.location.origin` as the live Traccar server endpoint."""

    p4_simple = """<b>3. Simple Explanation (Common Person):</b><br/>
A small GPS app on the driver's phone automatically tracks the bus speed and location every few seconds so everyone stays updated."""

    p4_flow = """<b>4. IoT Flow & Practical Example:</b><br/>
<i>Driver Phone GPS → Traccar Client HTTP GET → Flask Server Ingestion → Speed Unit Conversion → Real-Time Map Animation</i><br/>
<b>Example:</b> As Bus #4 moves down Doddaballapur Main Road at 45 km/h, the phone GPS automatically sends its speed and coordinates to the server."""

    p4_benefits = """<b>5. Benefits & FAQ:</b><br/>
• <b>Benefits:</b> Works on any standard smartphone without requiring expensive proprietary hardware.<br/>
• <b>FAQ:</b> <i>What happens if mobile network is temporarily lost?</i> Telemetry buffers locally and syncs automatically when signal is restored."""

    t_p4 = Table([
        [Paragraph(p4_summary, body_style)],
        [Paragraph(p4_tech, body_style)],
        [Paragraph(p4_simple, body_style)],
        [Paragraph(p4_flow, body_style)],
        [Paragraph(p4_benefits, body_style)]
    ], colWidths=[535])
    t_p4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#cbd5e1'))
    ]))
    story.append(t_p4)
    story.append(PageBreak())

    # ==========================================
    # PAGE 5: PARAMESH U R - QA, TESTING & AI GUARDIAN
    # ==========================================
    story.append(make_header_top_right_qr("ENS STOS — Quality Assurance & AI Safety Guardians", "Curriculum Vitae & Module Specification | Page 5 of 6", 5, "static/qr_codes/qr_page_5.png"))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_primary, spaceBefore=4, spaceAfter=6))

    cv5_text = """<b>NAME:</b> PARAMESH U R &nbsp;|&nbsp; <b>USN:</b> 1VA25CI078 &nbsp;|&nbsp; <b>DEPARTMENT:</b> Artificial Intelligence & ML (AIML)<br/>
<b>EMAIL:</b> parameshur.25aiml@saividya.ac.in &nbsp;|&nbsp; <b>ROLE:</b> Testing, Documentation & QA Engineer<br/>
<b>LINKEDIN:</b> <font color='#0284c7'><u>https://www.linkedin.com/in/paramesh-ur-7b4a95375</u></font><br/>
<b>RESPONSIBILITIES:</b> Tested AI Safety Guardian modules, AI Route Deviation Sirens, AI Driver Monitoring, and multi-browser responsive layouts."""

    t_cv5 = Table([[Paragraph(cv5_text, body_style)]], colWidths=[535])
    t_cv5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), c_card_bg),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_cv5)
    story.append(Spacer(1, 6))

    p5_summary = """<b>1. Page Summary:</b><br/>
Covers system testing methodologies, quality assurance validation, AI-driven emergency SOS siren alerts, AI driver fatigue monitoring, and AI route deviation detection engines."""

    p5_tech = """<b>2. Technical Explanation (For Engineers):</b><br/>
• <b>AI Route Deviation:</b> Evaluates bus coordinates against geofenced route corridors. Triggers visual/acoustic emergency sirens if boundary > 500m.<br/>
• <b>AI SOS Guardian:</b> Captures location, audio/camera clips, and dispatches multi-channel alerts to Driver, Parent, and Admin.<br/>
• <b>QA Test Matrix:</b> End-to-end testing across Chrome, Safari, Android WebViews, and high-load Socket.IO concurrency."""

    p5_simple = """<b>3. Simple Explanation (Common Person):</b><br/>
If a bus takes a wrong route or if an emergency happens, the system automatically sounds an alarm and sends emergency alerts to parents and college officers."""

    p5_flow = """<b>4. AI Emergency Workflow & Real-Life Example:</b><br/>
<i>SOS Pressed / Off-Route Detected → Camera/Location Capture → AI Classification → Acoustic Siren Trigger → Emergency Alert Sent</i><br/>
<b>Example:</b> If a bus strays off Doddaballapur Main Road, an emergency red alert pops up on the admin console and sounds a siren."""

    p5_benefits = """<b>5. Benefits & FAQ:</b><br/>
• <b>Benefits:</b> Instant emergency response, continuous safety monitoring, zero single points of failure.<br/>
• <b>FAQ:</b> <i>Can false alarms be cancelled?</i> Yes, drivers or admins can verify and resolve alerts directly from the safety console."""

    t_p5 = Table([
        [Paragraph(p5_summary, body_style)],
        [Paragraph(p5_tech, body_style)],
        [Paragraph(p5_simple, body_style)],
        [Paragraph(p5_flow, body_style)],
        [Paragraph(p5_benefits, body_style)]
    ], colWidths=[535])
    t_p5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#e2e8f0')),
        ('PADDING', (0,0), (-1,-1), 5),
        ('LINEBELOW', (0,0), (-1,-2), 0.5, colors.HexColor('#cbd5e1'))
    ]))
    story.append(t_p5)
    story.append(PageBreak())

    # ==========================================
    # PAGE 6: MASTER PROJECT DETAILS & ARCHITECTURE
    # ==========================================
    story.append(make_header_top_right_qr("PROJECT DETAILS & MASTER SYSTEM SPECIFICATION", "Sai Vidya Institute of Technology — Academic Year 2025–2026 | Page 6 of 6", 6, "static/qr_codes/qr_page_6.png"))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#0284c7'), spaceBefore=4, spaceAfter=6))

    tech_table_data = [
        [Paragraph("<b>LAYER / COMPONENT</b>", body_style), Paragraph("<b>TECHNOLOGIES & UTILITIES UTILIZED</b>", body_style)],
        [Paragraph("<b>Backend & Web Engine</b>", body_style), Paragraph("Python 3.11+, Flask Framework, Gunicorn WSGI Server, Werkzeug, Geopy", body_style)],
        [Paragraph("<b>Database & Security</b>", body_style), Paragraph("SQLAlchemy ORM, SQLite / PostgreSQL, Flask-Login, Bcrypt Password Hashing, RBAC", body_style)],
        [Paragraph("<b>Real-Time Telemetry</b>", body_style), Paragraph("Flask-SocketIO, WebSockets (3s sync interval), Traccar Client API Gateway", body_style)],
        [Paragraph("<b>Mapping & GIS</b>", body_style), Paragraph("Leaflet.js, OpenStreetMap, CARTO Dark Voyager, Esri Satellite, Geofencing Engine", body_style)],
        [Paragraph("<b>Frontend & UI/UX</b>", body_style), Paragraph("HTML5, CSS3 Glassmorphism, VisionOS UI Theme, Nothing OS Typography, Bootstrap 5", body_style)],
        [Paragraph("<b>Hardware & Sensors</b>", body_style), Paragraph("Smartphone GPS, UWB Smart RFID Cards, OBD-II Vehicle Diagnostic Readers", body_style)],
        [Paragraph("<b>AI Guardian Modules</b>", body_style), Paragraph("AI SOS Emergency Siren, AI Driver Fatigue Detection, AI Route Deviation Monitor", body_style)]
    ]
    t_tech = Table(tech_table_data, colWidths=[140, 395])
    t_tech.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#060913')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))
    
    story.append(Paragraph("<b>1. Complete System Architecture & Technology Stack</b>", h2_style))
    story.append(t_tech)
    story.append(Spacer(1, 6))

    wf_text = """<b>2. Master Workflow Specifications:</b><br/>
• <b>Student Authentication Workflow:</b> <i>Student Login → Bcrypt Hash Check → Role Verification (Student) → Dashboard Access → Live Map & Seat Count → ETA Prediction</i><br/>
• <b>GPS Telemetry Workflow:</b> <i>Phone GPS → Traccar Client → Flask Gateway (`/tracking/traccar/update`) → DB Update → Socket.IO Broadcast → Leaflet Map Refresh</i><br/>
• <b>AI Emergency SOS Workflow:</b> <i>SOS Button Pressed → Location/Camera/Audio Capture → AI Classification → Acoustic Siren → Multi-Role Emergency Broadcast</i><br/>
• <b>Attendance Workflow:</b> <i>Student Boards Bus → UWB Card / QR Scan → Attendance API → Database Logging → Parent SMS/Email Alert</i><br/>
• <b>UPI Payment Workflow:</b> <i>Fee Selection → PhonePe `upi://pay` Handoff → Secret PIN Entry → Payment Verification → Receipt Sequence ENS-REC-2026-XXXXXX</i>"""
    story.append(Paragraph(wf_text, body_style))
    story.append(Spacer(1, 6))

    team_data = [
        [Paragraph("<b>PROJECT TITLE:</b>", body_style), Paragraph("ENS Smart Transportation Operating System (ENS STOS)", body_style)],
        [Paragraph("<b>INSTITUTION:</b>", body_style), Paragraph("Sai Vidya Institute of Technology (SVIT), Rajanukunte, Bengaluru, Karnataka", body_style)],
        [Paragraph("<b>DEPARTMENTS:</b>", body_style), Paragraph("Computer Science & Engineering (CSE) & Artificial Intelligence & Machine Learning (AIML)", body_style)],
        [Paragraph("<b>PROJECT LEAD:</b>", body_style), Paragraph("Eshan S (USN: 1VA25CS042) — Project Lead & System Architect", body_style)],
        [Paragraph("<b>TEAM MEMBERS:</b>", body_style), Paragraph("• Manohar P (1VA25CS076) — Frontend UI/UX Developer<br/>• Arjun K V (1VA25CS014) — Backend & Database Developer<br/>• Pradeep Kumar Gorai (1VA25CI079) — IoT & Embedded Engineer<br/>• Paramesh U R (1VA25CI078) — QA & Testing Engineer", body_style)]
    ]
    t_team = Table(team_data, colWidths=[120, 315])
    t_team.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f1f5f9')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
        ('PADDING', (0,0), (-1,-1), 4),
    ]))

    final_qr_table = Table([
        [
            t_team,
            Table([
                [Image('static/qr_codes/qr_complete_project.png', width=70, height=70)],
                [Paragraph("<b>COMPLETE PROJECT<br/>ONLINE BUNDLE</b>", ParagraphStyle('FinalQRLbl', fontName='Helvetica-Bold', fontSize=6, leading=7.5, alignment=1))]
            ], colWidths=[90])
        ]
    ], colWidths=[435, 100])
    final_qr_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('ALIGN', (1,0), (1,-1), 'RIGHT'),
    ]))

    story.append(Paragraph("<b>3. Team Roster & Final Master QR Code</b>", h2_style))
    story.append(final_qr_table)

    doc.build(story)
    print("PDF ENS_STOS_Printable_Project_Documentation.pdf created successfully.")

if __name__ == '__main__':
    generate_pdf_doc()
