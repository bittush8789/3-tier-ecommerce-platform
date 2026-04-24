# 🛒 SecureShop: Modern 3-Tier E-Commerce Platform

**SecureShop** is a high-performance, 3-tier e-commerce application built with Next.js 16, FastAPI, and PostgreSQL. It features a modern, responsive user interface and a robust asynchronous backend API.

---

## ✨ Key Features

- **🛍️ Full Shopping Experience**: Product browsing, shopping cart, and order management.
- **🔐 Secure Authentication**: JWT-based authentication with protected frontend routes.
- **🚀 High Performance**: Next.js 16 (App Router) for a lightning-fast frontend experience.
- **⚙️ Async Backend**: FastAPI-powered backend for high-concurrency API performance.
- **📂 State Management**: Centralized client-side state management for a seamless UX.

---

## 🏗️ Project Architecture

SecureShop follows a classic 3-tier architecture, ensuring separation of concerns and scalability:

```mermaid
graph LR
    User([🌐 User Browser]) <--> Frontend[🖥️ Next.js Frontend]
    Frontend <-->|REST API / JSON| Backend[⚙️ FastAPI Backend]
    Backend <-->|SQL / ORM| DB[(📊 PostgreSQL DB)]
    
    subgraph "Presentation Layer"
        Frontend
    end
    
    subgraph "Application Layer"
        Backend
    end
    
    subgraph "Data Layer"
        DB
    end
```

The architecture consists of:
1.  **Presentation Layer**: Built with Next.js 16, providing a responsive and interactive user experience.
2.  **Application Layer**: A high-performance FastAPI backend that processes business logic and security.
3.  **Data Layer**: A persistent PostgreSQL database for reliable storage of products, users, and orders.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | Next.js 16, React 19, Tailwind CSS, Zustand, Framer Motion |
| **Backend** | FastAPI (Python 3.11+), Pydantic v2, SQLAlchemy 2.0 |
| **Database** | PostgreSQL 15 |
| **Styling** | Tailwind CSS 4 |

---

## 📁 Project Structure

```text
.
├── backend/               # FastAPI Application source code
├── frontend/              # Next.js 16 Frontend (App Router)
├── database/              # DB init scripts and migrations
├── docs/                  # Project documentation
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- **Node.js** 20+ & **npm** 10+
- **Python** 3.11+
- **PostgreSQL** 15+

### 1. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python main.py
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👨‍💻 Author

**Bittu Sharma** - *Software Engineer*
- GitHub: [@bittusharma](https://github.com/bittusharma)
- LinkedIn: [Your Profile](https://linkedin.com/in/yourprofile)

---
*Built with ❤️ to demonstrate modern full-stack development.*
