# Event Ticket Booking System

A full-stack event ticket booking application built using Django REST Framework and HTML, CSS, and JavaScript. Users can browse events, book tickets, view their bookings, and cancel reservations. Administrators can manage events and ticket availability.

## Features

### User Features
- User registration and login.
- JWT-based authentication.
- Browse upcoming events.
- Search and filter events.
- View event details and ticket availability.
- Book tickets.
- View personal booking history.
- Cancel eligible bookings.

### Admin Features
- Admin-only dashboard.
- Create, update, and delete events.
- Add seats to existing events.
- Manage event details and ticket prices.
- Role-based access control.

### Backend Features
- Django REST Framework APIs.
- JWT authentication.
- Input validation.
- Database transactions for booking operations.
- Conditional seat updates to prevent overselling.
- Automated API tests.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Django |
| API | Django REST Framework |
| Authentication | Simple JWT |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Version Control | Git |

## Project Structure

```text
event-ticket-booking/
├── backend/
│   ├── config/
│   ├── accounts/
│   ├── events/
│   ├── bookings/
│   └── manage.py
├── frontend/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── bookings.html
│   ├── admin.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       ├── config.js
│       ├── auth.js
│       ├── events.js
│       ├── bookings.js
│       └── admin.js
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rishee10/event-ticket-booking-system.git
cd event-ticket-booking-system
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install django djangorestframework djangorestframework-simplejwt django-cors-headers
```

Apply migrations:

```bash
python manage.py migrate
```

Create an administrator:

```bash
python manage.py createsuperuser
```

Start the backend:

```bash
python manage.py runserver
```

Backend API: `http://127.0.0.1:8000/api/`

### 3. Run the frontend

Open the project in VS Code and use the Live Server extension to launch:

`frontend/login.html`

The frontend communicates with:

`http://127.0.0.1:8000/api`

## Important API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register` | Register user |
| POST | `/api/auth/login` | User login |
| GET | `/api/auth/me` | Current user details |
| GET | `/api/events` | List events |
| POST | `/api/events` | Create event (admin) |
| GET | `/api/events/search` | Search events |
| GET | `/api/events/{id}` | Event details |
| PUT | `/api/events/{id}` | Update event (admin) |
| DELETE | `/api/events/{id}` | Delete event (admin) |
| POST | `/api/events/{id}/add-seats` | Add seats (admin) |
| POST | `/api/events/{id}/book` | Book tickets |
| GET | `/api/bookings/me` | View personal bookings |
| POST | `/api/bookings/{id}/cancel` | Cancel booking |

## Authentication and Permissions

- JWT access and refresh tokens are used for authentication.
- Normal users can browse events and manage their own bookings.
- Administrators are identified using Django's `is_staff` property.
- Event creation, updating, deletion, and seat management require administrator permissions.
- Backend permissions enforce access independently of frontend restrictions.

## Testing

Run all backend tests:

```bash
python manage.py test
```

**Test results: 35 tests passing.**

## My AI Usage

### AI Tool Used
- **ChatGPT (OpenAI)**

### How I Used AI

I used ChatGPT as a development assistant during the project for specific supporting tasks:

- Generated basic boilerplate code and initial project structures to speed up development.
- Took assistance in troubleshooting and fixing some authentication-related test cases.
- Used assistance for implementing JWT authentication-related components, including refresh token handling.
- Used it to understand errors, debug issues, and improve parts of the implementation.

### My Own Contribution

I independently designed and implemented the core application logic, including:

- Event management and CRUD operations.
- Ticket booking and cancellation workflows.
- Seat availability validation and updates.
- Booking-related business rules.
- API integration with the frontend.
- Overall application flow and feature integration.

## ScreenShots

<img width="1917" height="971" alt="Screenshot 2026-12-11 190326" src="https://github.com/user-attachments/assets/539223b2-48d7-4beb-bc50-1510778637d9" />

<img width="1917" height="962" alt="Screenshot 2026-12-11 190541" src="https://github.com/user-attachments/assets/79b6e37f-4ddb-431c-afe2-5c3a3658db8f" />

<img width="1917" height="968" alt="Screenshot 2026-12-11 190431" src="https://github.com/user-attachments/assets/8e33d69b-b758-42fb-90cc-c32f7b5ed175" />


<img width="1913" height="916" alt="Screenshot 2026-12-11 190420" src="https://github.com/user-attachments/assets/f9ceba07-1170-494d-bf00-51747616a370" />

<img width="1917" height="917" alt="Screenshot 2026-12-11 190526" src="https://github.com/user-attachments/assets/f54ec3dc-8bbe-4588-8aa3-a0a88dd321d4" />

<img width="1917" height="958" alt="Screenshot 2026-12-11 190443" src="https://github.com/user-attachments/assets/1b4ecd85-4309-4071-8bea-6489fe67ba90" />



### Reflection on AI Usage

AI helped reduce time spent on repetitive boilerplate code and debugging, allowing me to focus more on understanding and implementing the application's functionality. It was particularly useful when troubleshooting authentication and test-related issues.

However, I did not rely on AI to build the entire application. I wrote the core business logic myself, reviewed the suggested code, integrated the components, and tested the functionality. This project helped me understand how to use AI as a development assistant while maintaining ownership of the implementation.

## Future Improvements

- Online payment integration.
- Email booking confirmations.
- Event image uploads.
- Booking QR codes.
- Deployment with a production database.
