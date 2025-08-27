# Bincom Python Beginners Post-Training Test – Version 3.0

## Task 1: Fibonacci Series Generator
A Python program that prompts the user for a number and prints that many Fibonacci numbers.

File: fibonacci_generator.py

## Task 2: To-Do List App
A command-line To-Do List app using Python and PostgreSQL. Supports:
- Adding tasks
- Viewing tasks
- Updating status
- Deleting tasks

File: todo_app.py
Database: PostgreSQL (bincom_todo)
Table: todo (created via pgAdmin)

## How to Run
1. Install psycopg2-binary if not installed:
   pip install psycopg2-binary

2. Confirm Database Connection:
   Ensure you input your actual password for pgAdmin4!!! by navigating the section below starting from line 4 of todo_app.py;
       
       # Connect to PostgreSQL
        conn = psycopg2.connect(
            dbname="bincom_todo",       
            user="postgres",
            password="",  # INPUT your actual password FOR PGADMIN4!!! 
            host="localhost",
            port="5432"
        )
      
    
3. Run with:
   python todo_app.py
