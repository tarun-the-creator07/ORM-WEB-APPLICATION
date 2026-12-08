<img width="720" height="700" alt="image" src="https://github.com/user-attachments/assets/b4ba105a-9845-4f58-a30a-a9307dfc29f9" /># Django ORM – Food Order Management System

## Project Overview

The Django ORM Food Order Management System is a web-based application developed using Python and Django. It demonstrates Object Relational Mapping (ORM) by storing, managing, and retrieving food order details from a database.

The application uses Django ORM to perform database operations without writing SQL queries directly. It provides an admin interface to manage customer orders, restaurant details, food items, quantities, prices, and order statuses.

## Aim

To develop a Django web application to store and retrieve food order information using Object Relational Mapping (ORM).

## Technologies Used

- **Programming Language:** Python
- **Framework:** Django
- **ORM:** Django ORM
- **Database:** SQLite3
- **Frontend/Admin Interface:** Django Admin
- **IDE:** Visual Studio Code
- **Version Control:** Git and GitHub

## Features

- Add new food orders.
- View all food order details.
- Manage customer information.
- Store restaurant names.
- Maintain food item details.
- Track order quantity and total amount.
- Update order status.
- Search orders by customer, restaurant, or food item.
- Filter orders based on status and restaurant.
- Manage records through Django Admin.

## Database Model

The application contains an `Order` model with the following fields:

| Field | Description |
|---|---|
| id | Unique order ID |
| customer_name | Customer name |
| restaurant_name | Restaurant name |
| item_name | Food item name |
| quantity | Number of items ordered |
| total_amount | Total order amount |
| order_date | Date and time of order |
| status | Current order status |

### Order Status

- Pending
- Preparing
- Delivered
- Cancelled

## Project Structure

```text
Django-ORM-Project/
│
├── manage.py
├── db.sqlite3
│
├── FoodOrderProject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── orders/
    ├── migrations/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── tests.py
    └── views.py
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/tarun-the-creator07/ORM-WEB-APPLICATION.git
```

### 2. Navigate to the Django Project

```bash
cd ORM-WEB-APPLICATION/Django-ORM-Project
```

### 3. Install Django

```bash
python -m pip install -r requirements.txt
```

### 4. Create Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User

```bash
python manage.py createsuperuser
```

### 6. Load Sample Orders

```bash
python manage.py loaddata orders/fixtures/orders.json
```

### 7. Run the Application

```bash
python manage.py runserver
```

## Access the Application

Open the following URL in your browser:

**Django Admin:**http://127.0.0.1:5000/

Log in using your superuser credentials to manage food orders.

## Sample Records

The project includes 10 sample food orders from Swiggy and Zomato-style restaurants for testing and demonstration.
## CODE
<img width="720" height="700" alt="image" src="https://github.com/user-attachments/assets/769cdce9-63a6-41e9-81d2-3ee98e38868e" />
## WWEB PAGE LOOKS
<img width="545" height="500" alt="image" src="https://github.com/user-attachments/assets/ea6b70a2-99d2-4942-b6f1-87f594ff9404" />


## OUTPUT

Thus, the Django ORM Food Order Management System was developed successfully using Python and Django. The application demonstrates how ORM can be used to create, store, retrieve, and manage food order information efficiently through a database.

## Author

**Tarun**

GitHub: https://github.com/tarun-the-creator07
