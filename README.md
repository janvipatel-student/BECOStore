# BECO – Homecare and Personal Care E-Commerce System

## Project Overview

BECO is a web-based e-commerce application developed using Python Django. It provides an online platform for selling homecare, cleaning, and personal care products.

Customers can explore product categories, view product details, add products to their cart, place orders, and track their purchases.

The system also supports product variants, bundles, promotional offers, and customer reviews. Administrators can manage products, inventory, orders, and customer information.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap

### Backend
- Python 3.x
- Django
- Django REST Framework (DRF)

### Database
- SQLite

## Main Features

### Customer Features
- User registration and login
- Browse product categories
- View product details
- View product variants
- Add products to cart
- Update cart quantities
- Checkout and place orders
- View order history
- Track order status
- Submit product reviews

### Admin Features
- Manage categories
- Manage products
- Manage product variants
- Manage inventory
- Manage customer orders
- Manage promotional offers
- Manage product bundles
- Manage customer information

### REST API Features
- Products API
- Categories API
- Cart API
- Orders API
- Reviews API

## Project Structure

```text
BECOStore/
│
├── accounts/
├── administration/
├── bundles/
├── cart/
├── categories/
├── config/
├── core/
├── orders/
├── products/
├── promotions/
├── reviews/
├── variants/
├── templates/
├── static/
├── media/
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/janvipatel-student/BECOStore.git
```

### 2. Open Project Folder

```bash
cd BECOStore
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install Django Pillow djangorestframework
```

### 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

### 8. Open Website

http://127.0.0.1:8000/

## API Endpoints

| API | Endpoint |
|---|---|
| Products | /api/products/ |
| Categories | /api/categories/ |
| Cart | /api/cart/ |
| Orders | /api/orders/ |
| Reviews | /api/reviews/ |

## Database

SQLite is used as the development and testing database.

## Developer

Developed as an MSc academic project.

## License

This project is developed for academic and educational purposes.