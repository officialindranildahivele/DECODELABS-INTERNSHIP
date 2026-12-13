# DECODELABS — Internship Projects 🚀

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat&logo=javascript&logoColor=black) ![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat&logo=node.js&logoColor=white) ![Express](https://img.shields.io/badge/Express-000000?style=flat&logo=express&logoColor=white) ![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat)

Professional portfolio repository for two internship-style projects: a responsive frontend landing page and a backend user management API.

## Project Overview

This repository demonstrates clean frontend and backend engineering with polished documentation, modular architecture, and reproducible local setup. It is optimized for recruiter review and open-source presentation.

## ⭐ Highlights

- Responsive landing page built with HTML5, CSS3, and JavaScript
- User management REST API built with Node.js and Express.js
- Modular architecture with a clear and professional project structure
- Clean, recruiter-friendly documentation
- Input validation and robust error handling
- Well-organized GitHub presentation for portfolio review

## 📸 Project Preview

### 🌐 Project 1 — Responsive Landing Page

![Desktop Preview](Project1/screenshots/desktop-preview.svg)

![Mobile Preview](Project1/screenshots/mobile-preview.svg)

---

### 🚀 Project 2 — User Management API

![Server Running](Project2/screenshots/server-running.svg)

![Get Users](Project2/screenshots/get-users.svg)

## Projects 📁

| Project | Type | Description |
|---------|------|-------------|
| [Project 1 – Responsive Landing Page](Project1/README.md) | Frontend | Agency-style responsive homepage with accessible interactions |
| [Project 2 – User Management API](Project2/README.md) | Backend | Express.js REST API for CRUD operations with validation |

## 🛠 Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Node.js
- Express.js
- CORS
- Nodemon

### Tools
- Git
- GitHub
- GitHub Actions
- Jest
- Python unittest
- VS Code
- Postman

## 📚 Skills Demonstrated

- Responsive Web Design
- REST API Development
- CRUD Operations
- Express Middleware
- Error Handling
- Input Validation
- Unit Testing
- Continuous Integration
- Git & GitHub Workflow
- Documentation
- Project Structure
- RESTful Architecture

## Repository Structure 📂

```text
DECODELABS-INTERNSHIP/
├── README.md
├── LICENSE
├── Project1/
└── Project2/
```

## Installation

Clone the repository and install dependencies for the project you want to run.

```bash
git clone https://github.com/officialindranildahivele/DECODELABS-INTERNSHIP.git
```

### Run Project 2 (API)

```bash
cd DECODELABS-INTERNSHIP/Project2
npm install
npm run dev
```

### Run Project 1 (Landing Page)

```bash
cd DECODELABS-INTERNSHIP/Project1
python3 server.py
```

Then open:

```text
http://localhost:8000
```

## Automated tests

The GitHub Actions workflow runs the Project 1 contact endpoint tests and the Project 2 Jest unit tests on pushes and pull requests. Run them locally from the repository root:

```bash
python3 -m unittest discover -s Project1/tests -v
npm ci --prefix Project2
npm test --prefix Project2
```

## Author 👨‍💻

**Indranil Dahivele** — https://github.com/officialindranildahivele

## License

MIT License — see the `LICENSE` file for details.

## 📌 Key Takeaways

This repository showcases practical frontend and backend development completed during the DecodeLabs Internship, with emphasis on clean code, modular architecture, documentation, Git workflow, and software engineering best practices.
