# VolunConnect 🌱
A web platform that connects volunteers and organizations to simplify applying for and managing volunteer opportunities.

## 🌍 Project Idea
VolunConnect is a platform where volunteers can find meaningful opportunities and organizations can manage volunteer tasks efficiently.

## 🧩 Story
- Volunteers can register an account, add their skills, and specify their availability.
- Organizations can create an account, describe their mission, and post volunteer tasks.
- Volunteers can browse available tasks and apply for the ones that match their interests or skills.
- Organizations can view volunteer applications, then accept or reject applicants based on suitability.
- Future feature: Users (volunteers and organizations) can communicate through an integrated messaging system to coordinate tasks and share updates.

## 🏗️ Project Structure
The project is built with **Django** and follows an app-based structure:

myproject/
│
├─ manage.py
├─ myproject/               
│
├─ templates/              
│   └─ base.html
│
├─ static/                 
│   └─ css/
│ 
│
├─ volunteers/           
│   ├─ migrations/
│   ├─ templates/
│   │   └─ volunteers/
│   │       ├─ profile.html
│   │       ├─ edit_profile.html
│   │       └─ volunteer_dashboard.html
│   ├─ static/
│   │   └─ volunteers/
│   │       └─ css/
│   │   
│   ├─ models.py
│   ├─ views.py
│   ├─ forms.py
│   ├─ urls.py
│   └─ admin.py
│
├─ organizations/           
│   ├─ migrations/
│   ├─ templates/
│   │   └─ organizations/
│   │       ├─ profile.html
│   │       ├─ edit_profile.html
│   │       ├─ dashboard.html
│   │       └─ post_task.html
│   ├─ static/
│   │   └─ organizations/
│   │ 
│   ├─ models.py
│   ├─ views.py
│   ├─ forms.py
│   ├─ urls.py
│   └─ admin.py
│
├─ tasks/                  
│   ├─ migrations/
│   ├─ templates/
│   │   └─ tasks/
│   │       ├─ task_list.html
│   │       ├─ task_detail.html
│   │       └─ apply_task.html
│   │ 
│   ├─ static/
│   │   └─ tasks/
│   │ 
│   ├─ models.py
│   ├─ views.py
│   ├─ forms.py
│   ├─ urls.py
│   └─ admin.py


### Apps:
- **volunteers/**: Profiles, volunteer dashboard, edit profile
- **organizations/**: Organization profiles, dashboard, post tasks
- **tasks/**: Task management, task applications

### Models:
- `Volunteer` – stores volunteer info (skills, availability, user link)
- `Organization` – stores organization info (description, user link)
- `Task` – stores tasks posted by organizations
- `TaskApplication` – stores volunteer applications to tasks

### Templates & Static Files:
- Each app has its own `templates/app_name/` and `static/app_name/` folder
- All pages inherit from `base.html`
- Static files include CSS, JS, and images

### URLs & Views:
- Each app has its own `urls.py`
- Project-level `urls.py` includes all app URLs

### Forms:
- Volunteer registration/edit forms
- Organization registration/edit forms
- Task creation forms
- Task application forms

## 🔑 Features
- User authentication (registration/login/logout)
- Volunteer dashboard and profile management
- Organization dashboard and task management
- Task browsing and application by volunteers
- Accept/reject applications by organizations
- Responsive UI with reusable templates

## ⚡ Future Enhancements
- Integrated messaging system between volunteers and organizations
- Search & filter tasks by skills, location, or availability
- Notifications for application status updates
- Admin panel enhancements for better monitoring

## 📂 Getting Started
1. Clone the repository:
```bash

