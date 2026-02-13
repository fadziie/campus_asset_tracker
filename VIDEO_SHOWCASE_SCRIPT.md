# Campus Asset Tracker - Video Showcase Script

## 7-10 Minute Presentation

---

## VIDEO PRODUCTION CHECKLIST

### Technical Setup

- [ ] Screen recording software ready (OBS, ScreenFlow, etc.)
- [ ] Audio recording clear (microphone tested)
- [ ] 1080p or higher resolution
- [ ] Git repository cloned locally or displayed
- [ ] Application running on localhost
- [ ] Database initialized with seed data
- [ ] Clear lighting for any webcam segments
- [ ] Browser zoomed to readable size

### Audio/Video Quality

- [ ] Speak clearly and at natural pace
- [ ] Minimize background noise
- [ ] Ensure screen is clearly visible
- [ ] Title slides for each section
- [ ] Cursor movements smooth and deliberate

---

## SCRIPT (Approximate 8-10 Minutes)

### INTRO (0:00-0:30) - 30 seconds

**Visual**: Title slide with project name
**Audio**:
"Hello, I'm [Your Name], and I'm presenting the Campus Asset Tracker project. This is a comprehensive web-based inventory management system I developed to address the challenge of tracking furniture and appliances across five student facilities on campus. Over the next 8-10 minutes, I'll walk you through all the project artifacts and demonstrate how the system works."

---

### SECTION 1: PROJECT OVERVIEW (0:30-1:30) - 1 minute

**Visual**: Show PROJECT_REPORT.md document
**Audio**:
"Let me start with a quick overview of what this project accomplishes. The Campus Asset Tracker tracks inventory items across five facilities on campus: Winder Street, Kenrol, Hawaii East, Hawaii West, and Hawaii Central.

The system manages over 55 assets including furniture and appliances. It provides real-time search capabilities, comprehensive statistical reporting, and secure role-based access control.

The core requirements we met include:

- Web-based interface accessible on all devices
- SQLite database for reliable data storage
- User authentication with admin and viewer roles
- Real-time asset search functionality
- Inventory reports with statistics
- Responsive design for mobile, tablet, and desktop"

---

### SECTION 2: DATABASE SCHEMA DIAGRAM (1:30-2:30) - 1 minute

**Visual**: Display DATABASE_SCHEMA.md
**Audio**:
"Let me show you the database architecture. The system uses three main tables:

First, the Facilities table stores information about each campus location. We have five facilities: Winder St, Kenrol, Hawaii East, Hawaii West, and Hawaii Central.

Second, the Assets table contains detailed information about each inventory item including its name, category, the facility it's located in, and its current status. The facility_id creates a foreign key relationship, linking each asset to its facility.

Third, the Users table handles authentication with username, password hash, and role information. We support two roles: admin for full system access and viewer for read-only access.

The schema includes proper constraints and indexes to ensure data integrity and query performance."

---

### SECTION 3: WIREFRAMES & UI/UX DESIGN (2:30-3:45) - 1 minute 15 seconds

**Visual**: Display WIREFRAMES.md showing different pages
**Audio**:
"Here are the wireframes showing the application flow and layout. Let me highlight the key pages:

The Login page provides secure access with username and password authentication.

The Dashboard gives users quick access to major functions - asset management, inventory viewing, and search capabilities.

The Assets page displays a complete list of all inventory items with columns for name, category, facility, and status. Admins can add, edit, or delete assets from this view.

The Add/Edit Asset forms use dropdown selects for categories and facilities to ensure consistent data entry. These forms are fully responsive on mobile devices.

The Search page enables real-time multi-field searching across asset names, facilities, and categories - getting results instantly as users type.

The Reports page shows comprehensive statistics including total asset count, breakdown by category, status distribution, and assets per facility.

Finally, the Facilities page displays all campus locations with asset counts and allows admins to add new facilities.

All pages feature a responsive design that adapts to desktop, tablet, and mobile screens."

---

### SECTION 4: GITHUB REPOSITORY (3:45-4:30) - 45 seconds

**Visual**: Show GitHub repository (either webpage or folder structure)
**Audio**:
"Now, let's look at the GitHub repository where all project artifacts are stored. The repository contains:

- The complete Flask application source code
- Database initialization script with 55 seed assets
- All HTML templates for the user interface
- CSS stylesheet with responsive design
- Database schema documentation
- Wireframes and UI design documentation
- This comprehensive project report

All code follows best practices with clear comments and proper structure. The repository serves as the definitive source for the project and enables version control and collaboration."

---

### SECTION 5: APPLICATION DEMONSTRATION (4:30-7:30) - 3 minutes

**Visual**: Live application running in browser

#### 5A: Login & Authentication (4:30-5:00)

**Audio**:
"Now let me show you the application in action. Starting with the login page. I'll log in as an admin user to demonstrate full access. The system uses secure password hashing with werkzeug to protect user credentials."

**Steps**:

1. Show login page
2. Enter admin credentials
3. Demonstrate successful login

#### 5B: Dashboard & Navigation (5:00-5:15)

**Audio**:
"After logging in, we see the dashboard which provides quick navigation to all major functions. The header shows we're logged in as an admin, giving us access to all features."

**Steps**:

1. Show dashboard page
2. Highlight navigation menu

#### 5C: Assets Management (5:15-5:45)

**Audio**:
"Let's view the complete assets list. This page shows all 55+ inventory items with their categories, assigned facilities, and current status. Notice the color-coded status badges - green for active, red for inactive, and yellow for maintenance.

As an admin, I can add new assets, edit existing ones, or delete assets as needed. Each asset is linked to a specific facility, which helps us track inventory distribution."

**Steps**:

1. Navigate to Assets page
2. Show the table with all assets
3. Highlight status badges and their colors
4. Point out admin action buttons

#### 5D: Add New Asset (5:45-6:00)

**Audio**:
"Let me demonstrate adding a new asset. I'll click the Add Asset button to show the form. Notice that the form uses dropdown selects for category and facility - this ensures consistent data entry rather than allowing free-text input which could cause inconsistencies."

**Steps**:

1. Click "Add Asset" button
2. Show the form with dropdown selects
3. Fill in sample data
4. Submit (or close without saving)

#### 5E: Real-Time Search (6:00-6:30)

**Audio**:
"One of the key features is real-time search. I can search by asset name, facility, or category. Let me search for 'microwave' and you'll see the results appear instantly. The search is case-insensitive and searches across multiple fields, making it easy to find specific items. This search functionality is available to both admin and viewer users."

**Steps**:

1. Go to Search page
2. Type in search query (e.g., "microwave")
3. Show instant results
4. Try another search (e.g., facility name)

#### 5F: Reports & Statistics (6:30-7:00)

**Audio**:
"The Reports page provides valuable insights into inventory distribution. We can see the total number of assets, breakdown by category showing how much furniture versus appliances we have, and status distribution showing active versus inactive items.

This information helps facility managers make informed decisions about inventory management and maintenance needs."

**Steps**:

1. Navigate to Reports page
2. Show total assets count
3. Show category breakdown with statistics
4. Show status distribution
5. Show facility asset counts

#### 5G: Facilities Management (7:00-7:30)

**Audio**:
"The Facilities page shows all our campus locations and the number of assets at each facility. Admins can add new facilities using the Add Facility button. Each facility card shows the location name, asset count, and a link to view all assets assigned to that facility.

This gives facility managers complete visibility into their inventory."

**Steps**:

1. Navigate to Facilities page
2. Show all 5 facilities with asset counts
3. Click "Add Facility" to show admin capability
4. Show the form (don't necessarily save)

---

### SECTION 6: RESPONSIVE DESIGN DEMONSTRATION (7:30-8:15) - 45 seconds

**Visual**: Show application on different screen sizes
**Audio**:
"The application is fully responsive and works on all device sizes. Let me show you how it adapts to different screens.

On desktop, we have the full multi-column layout with complete navigation and detailed data tables.

On tablet, the layout adjusts with better touch targets and optimized spacing for smaller screens.

On mobile phones, the interface stacks vertically with full-width elements and touch-friendly buttons. The navigation remains accessible, and all features work seamlessly."

**Steps**:

1. Show desktop view (1200px+)
2. Show tablet view (768px)
3. Show mobile view (<480px)
4. Demonstrate form responsiveness

---

### SECTION 7: KEY ACHIEVEMENTS & IMPACT (8:15-8:45) - 30 seconds

**Visual**: Back to documentation or summary slide
**Audio**:
"Let's recap what we've accomplished with the Campus Asset Tracker:

We've successfully tracked 55+ inventory items across 5 student facilities. The system provides instant search capabilities across multiple fields. Comprehensive reporting shows distribution of assets by category, status, and facility.

Security is implemented through user authentication and role-based access control. The interface is fully responsive, working perfectly on desktop, tablet, and mobile devices. And the code is well-documented with clear database schema and UI wireframes.

Most importantly, this system provides real operational value by centralizing inventory management, reducing manual processes, and enabling data-driven facility management."

---

### CONCLUSION (8:45-9:00) - 15 seconds

**Visual**: Final project summary slide
**Audio**:
"The Campus Asset Tracker is a complete, production-ready inventory management system that meets all project requirements. It demonstrates full-stack web development including database design, backend API development with Flask, and responsive frontend design.

All artifacts including source code, database schema, wireframes, and this comprehensive report are available in the GitHub repository. Thank you for reviewing this project!"

---

## PRODUCTION NOTES

### Timing Guide

- **Total Duration**: 8-10 minutes (not exceeding 10 minutes)
- **Section Timing** (can be adjusted):
  - Intro: 0:30
  - Overview: 1:00
  - Database: 1:00
  - Wireframes: 1:15
  - GitHub: 0:45
  - Demo: 3:00
  - Responsive: 0:45
  - Achievements: 0:30
  - Conclusion: 0:15
  - **Total**: 9:00 minutes

### Presentation Tips

1. **Speak clearly** - Enunciate your words
2. **Moderate pace** - Not too fast, not too slow
3. **Use pauses** - Let viewers process information
4. **Point and click** - Use cursor to highlight UI elements
5. **Show, don't tell** - Demonstrate features rather than just describing them
6. **Engage audience** - Explain WHY, not just WHAT
7. **Technical accuracy** - Ensure correct terminology
8. **Professional tone** - Maintain composure throughout

### Recording Environment

- **Minimize distractions** - Close unnecessary tabs/applications
- **Use high contrast** - Ensure text is clearly visible
- **Test audio levels** - Record a short test first
- **Stable internet** - If showing live deployment
- **Backup plan** - Have local demo ready

### Post-Production Checklist

- [ ] Video is under 10 minutes
- [ ] Audio is clear and at consistent volume
- [ ] Screen resolution is sharp and readable
- [ ] No sensitive information visible (passwords, etc.)
- [ ] All required artifacts are shown and discussed
- [ ] Video can be easily understood by someone unfamiliar with the project
- [ ] Export in standard format (MP4, MOV, WebM)
- [ ] Test video before final submission

---

## ARTIFACTS TO DISPLAY IN VIDEO

✅ **Source Code**

- Flash app.py showing key routes
- init_db.py showing seed data
- Template files

✅ **Database Schema**

- DATABASE_SCHEMA.md with ER diagram
- Show table relationships and constraints

✅ **Wireframes**

- WIREFRAMES.md showing all page layouts
- Navigation flow diagram

✅ **GitHub Repository**

- Source code repository
- File structure and organization

✅ **Working Application**

- Login functionality
- Asset management
- Search feature
- Reports
- Facilities management

✅ **Responsive Design**

- Desktop view
- Tablet view
- Mobile view

✅ **Project Report**

- PROJECT_REPORT.md
- Documentation and analysis

---

## SCRIPT FOR ALTERNATIVE VIDEO FORMAT (Screenless)

If you prefer to record with a webcam + slides instead of screen recording:

**Format**:

- 50% webcam (you speaking)
- 50% screen share (artifacts + application)

**Structure**:

1. **Intro (you on camera)**: Explain project purpose
2. **Overview (slides)**: Show requirements and goals
3. **Architecture (slides)**: Database schema and system design
4. **Demo (screen)**: Live application walkthrough
5. **Conclusion (you on camera)**: Recap impact and achievements

This format is more engaging and personal while still showing all technical details.

---

## VIDEO SUBMISSION GUIDELINES

### File Requirements

- Format: MP4, MOV, or WebM
- Resolution: 1080p (1920x1080) or 720p (1280x720) minimum
- Frame Rate: 30fps or 60fps
- Codec: H.264 video, AAC audio
- File Size: Under 500MB if possible

### Upload Options

1. **YouTube Private Link** - Share unlisted video
2. **Google Drive** - Share with instructor
3. **Canvas Assignment** - Direct upload if available
4. **GitHub** - Include link in README.md

### Accessibility

- **Generate auto-captions** (YouTube does this)
- **Provide transcription** (optional but helpful)
- **Ensure clear audio** - No background noise
- **Include text overlays** - Label sections clearly

---

## FINAL CHECKLIST BEFORE SUBMISSION

- [ ] Video is 7-10 minutes long
- [ ] All artifacts are shown and discussed
- [ ] Audio is clear and intelligible
- [ ] Video/screen is sharp and readable
- [ ] No sensitive information (passwords, keys)
- [ ] Professional presentation
- [ ] Project report is complete and detailed
- [ ] All source code is included
- [ ] Database schema is documented
- [ ] Wireframes are comprehensive
- [ ] GitHub repository is public and organized
- [ ] Video link is shareable
- [ ] All files are properly submitted

---

**Good luck with your video! Make it engaging and informative while showcasing your hard work!**
