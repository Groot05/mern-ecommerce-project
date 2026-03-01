--> VegE Island – MERN E-commerce Web Application

VegE Island is a full-stack MERN e-commerce web application for online vegetable shopping.
It features user authentication, product management, and Stripe payment integration for a complete shopping experience.

-->Features

User signup and login functionality

Product upload and listing

RESTful API integration with Express.js and MongoDB

Stripe checkout session for secure payments

Responsive UI built with React.js

Modular backend structure using Express and Mongoose

--> Tech Stack

Frontend

React.js

Axios

CSS / Tailwind CSS (if used)

Backend

Node.js

Express.js

MongoDB (Mongoose)

Payment Integration

Stripe Checkout

--> Project Structure
VegE-Island/
├── frontend/   → React frontend
├── backend/    → Express backend & APIs
├── README.md
└── .gitignore
⚙️ Installation & Setup
Backend
cd backend
npm install
npm start

Server runs on:

http://localhost:8080
Frontend
cd frontend
npm install
npm start

React app runs on:

http://localhost:3000

⚠️ Backend is optional if you just want to see the frontend UI.

💳 Stripe Payment Flow

Cart items are sent from frontend to backend.

Backend creates a Stripe checkout session with dynamic line items.

Session ID is returned to frontend.

User is redirected to Stripe hosted payment page.

🔮 Future Enhancements

JWT-based authentication

Password hashing using bcrypt

Admin panel for product and order management

Order history and database persistence

Deployment to cloud platforms (Render / Netlify)
