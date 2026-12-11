<div align="center">

⚡ DJANGO PROJECT

Beyond the Basics. Building with Django.

A journey from Python fundamentals to backend engineering.

<br>
<a href="https://github.com/singhriteeka/DjangoProject">
  <img src="https://img.shields.io/badge/PROJECT-DJANGO-092E20?style=for-the-badge&logo=django&logoColor=white">
</a>
<img src="https://img.shields.io/badge/LANGUAGE-PYTHON-3776AB?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/FOCUS-BACKEND%20DEVELOPMENT-6C63FF?style=for-the-badge">

Explore Repository •
Tech Stack •
Learning Roadmap •
Getting Started

<br>
<img src="https://capsule-render.vercel.app/api?type=rect&color=092E20&height=3&section=header" width="100%">
</div>

🧠 THE VISION

Great developers aren’t built by reading documentation alone. They’re built by understanding concepts, writing code, breaking things, debugging, and building again.

DjangoProject is my hands-on development workspace dedicated to exploring the Django web framework and strengthening my backend engineering foundations.

This repository brings together multiple independent Django projects, practical implementations, experiments, and learning exercises developed throughout my backend development journey.

From understanding Django’s architecture to implementing dynamic templates, URL routing, backend logic, database concepts, and form validation, every project contributes to a deeper understanding of how modern web applications work behind the scenes.

The objective is simple:

Move beyond writing code and learn to engineer applications.

⸻

⚙️ TECHNOLOGY STACK

Technology	Role
Python	Backend Programming
Django	Backend Web Framework
HTML5	Web Structure
Django Template Language (DTL)	Dynamic Template Rendering
Django Forms	Form Handling and Validation
SQLite	Development Database
Git	Version Control
GitHub	Code Management and Collaboration

⸻

📂 REPOSITORY OVERVIEW

The repository contains multiple independent Django practice projects, organized as I progress through different stages of backend development.

DjangoProject/
│
├── Django2/
│   └── oneproject/
│
├── firstProject/
├── thirdProject/
├── fourthproject/
├── fifthproject/
├── sixthproject/
├── seventhproject/
├── eightproject/
├── ninthproject/
├── Tenthproject/
├── eleventhproject/
├── twelfthproject/
├── thirteenthproject/
├── fourteenthproject/
├── fifteenthproject/
├── sixteenthproject/
│
├── Seventeenthproject/
│   ├── Seventeenthproject/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── form_validation/
│   │   ├── forms.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── templates/
│   │   │   └── index.html
│   │   ├── static/
│   │   │   ├── css/
│   │   │   └── js/
│   │   └── migrations/
│   │
│   ├── manage.py
│   └── .gitignore
│
└── README.md

Note: Each project represents a separate learning stage. Individual project structures and implementations may vary.

⸻

🏗️ CORE CONCEPTS & EXPLORATIONS

This repository focuses on developing a practical understanding of Django through implementation.

01 — Django Fundamentals

* Django project and application structure.
* Django’s MVT architecture.
* Application configuration.
* Development server.
* Understanding Django’s request-response lifecycle.

02 — URL Routing & Views

* URL configuration.
* URL patterns.
* Function-based views.
* HTTP request and response handling.
* Connecting URLs with application views.

03 — Templates & Dynamic Rendering

* HTML templates.
* Django Template Language.
* Template variables and filters.
* Conditional statements and loops.
* Template inheritance.

04 — Python Integration

* Python classes and objects.
* Passing Python data into templates.
* Working with dictionaries and lists.
* Dynamic application content.
* Integrating Python logic with Django applications.

05 — Database & Backend Development

* Django models.
* Database migrations.
* Django ORM fundamentals.
* Database interaction.
* Backend application architecture.

06 — Forms & Validation

Exploring how Django handles user input and validates submitted data.

* Creating Django Forms using forms.Form.
* Understanding form fields and widgets.
* Using labels and placeholders.
* Handling form submissions.
* Understanding is_valid().
* Accessing cleaned_data.
* Implementing field-level validation using clean_<fieldname>().
* Handling validation errors using ValidationError.
* Understanding Django’s form validation workflow.

07 — Application Development Practices

* Organizing Django applications.
* Separating application logic.
* Debugging and troubleshooting.
* Improving code readability.
* Understanding maintainable backend development.

⸻

🆕 LATEST PROJECT — SEVENTEENTH PROJECT

Django Form Validation

Focus: Backend Form Handling & Custom Validation

The Seventeenthproject explores Django’s built-in form handling and validation system through a practical form implementation.

The project focuses on understanding how Django processes user input, validates submitted information, and manages validation errors.

Key Implementations:

* Creating forms using Django’s forms.Form.
* Defining fields such as name, age, and email.
* Customizing form widgets using HTML attributes.
* Implementing field-level validation.
* Using cleaned_data to access validated information.
* Understanding the clean_<fieldname>() validation method.
* Raising ValidationError for invalid input.
* Handling valid and invalid form submissions.

Important Django Concepts:

Concept	Purpose
forms.Form	Defines a Django form
CharField	Handles text input
IntegerField	Handles integer input
EmailField	Validates email-format input
is_valid()	Checks form validity
cleaned_data	Provides validated form data
clean_<fieldname>()	Implements custom field validation
ValidationError	Raises form validation errors

Project Structure:

Seventeenthproject/
│
├── Seventeenthproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── form_validation/
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   └── migrations/
│
└── manage.py

The goal of this implementation is to understand how Django handles form validation on the backend rather than relying only on client-side validation.

⸻

🗺️ MY DJANGO LEARNING ROADMAP

<div align="center">
       PYTHON FOUNDATIONS
                │
                ▼
          DJANGO BASICS
                │
                ▼
       PROJECT ARCHITECTURE
                │
                ▼
          URLS & VIEWS
                │
                ▼
       TEMPLATES & DTL
                │
                ▼
        MODELS & DATABASES
                │
                ▼
        FORMS & VALIDATION
                │
                ▼
       AUTHENTICATION & AUTHORIZATION
                │
                ▼
            DJANGO ORM
                │
                ▼
       DJANGO REST FRAMEWORK
                │
                ▼
      PRODUCTION DEVELOPMENT
</div>

The destination: Building scalable, maintainable, secure, and production-ready backend applications.

⸻

💻 GETTING STARTED

Want to explore the projects locally? Follow these steps.

1. Clone the Repository

git clone https://github.com/singhriteeka/DjangoProject.git

2. Open the Repository

cd DjangoProject

3. Create a Virtual Environment

python3 -m venv dpro

4. Activate the Environment

macOS / Linux

source dpro/bin/activate

Windows

dpro\Scripts\activate

5. Install Django

python3 -m pip install django

6. Navigate to a Django Project

For example, to run the latest Seventeenthproject:

cd Seventeenthproject

7. Apply Database Migrations

python3 manage.py migrate

8. Launch the Development Server

python3 manage.py runserver
<div align="center">

LOCAL DEVELOPMENT SERVER

http://127.0.0.1:8000/

</div>

Note: These are general setup instructions. Individual projects may require different dependencies, Django versions, or environment configurations. Check the respective project before running it.

⸻

🔬 HOW I BUILD & LEARN

My approach to development follows a continuous improvement cycle:

Stage	Process
01	🧠 Understand the Concept
02	💻 Implement the Code
03	🧪 Experiment with Functionality
04	🔍 Debug and Solve Problems
05	⚙️ Refine the Implementation
06	🚀 Apply Knowledge to Projects

I focus on understanding why something works, not just memorizing how to write it.

⸻

🚀 WHAT’S COMING NEXT?

The journey continues beyond the fundamentals.

Area	Future Exploration
Backend Engineering	Advanced Django Architecture
Database	ORM, Query Optimization & Relationships
Security	Authentication, Authorization & Permissions
Forms	Advanced Django Forms & ModelForms
APIs	Django REST Framework
Integration	Frontend & Backend Communication
Testing	Django Testing & Debugging
Deployment	Cloud Hosting & Production Configuration

⸻

👨‍💻 DEVELOPER

<div align="center">
<img src="https://github-readme-stats.vercel.app/api?username=singhriteeka&show_icons=true&theme=transparent&hide_border=true&rank_icon=github" width="70%">

RITEEKA SINGH

B.Sc. Information Technology Management Student

Aspiring Full-Stack Developer | Python & Django Enthusiast

Interested in backend engineering, web technologies, problem-solving, and building meaningful software.

<br>
<a href="https://github.com/singhriteeka">
  <img src="https://img.shields.io/badge/GitHub-Follow%20My%20Journey-181717?style=for-the-badge&logo=github">
</a>
<a href="https://github.com/singhriteeka/DjangoProject">
  <img src="https://img.shields.io/badge/Explore-DjangoProject-092E20?style=for-the-badge&logo=django&logoColor=white">
</a>
</div>

⸻

<div align="center">
<img src="https://capsule-render.vercel.app/api?type=waving&color=092E20&height=120&section=footer">

⚡ BUILD. BREAK. DEBUG. REBUILD.

Every line of code is a step towards becoming a better engineer.

Learning continuously. Building consistently. Improving relentlessly.

</div>
