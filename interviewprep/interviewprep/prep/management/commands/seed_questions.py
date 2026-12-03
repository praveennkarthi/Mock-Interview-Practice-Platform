from django.core.management.base import BaseCommand

from prep.models import Category, Question

# (question, "keywords, comma, separated", model answer)
DATA = {
    "Python": [
        ("What is the difference between a list and a tuple?",
         "mutable, immutable, tuple, hashable",
         "A list is mutable, so items can change after creation. A tuple is immutable and hashable, so it can be used as a dictionary key."),
        ("What are decorators in Python?",
         "function, wrapper, modify, @, behavior",
         "A decorator is a function that wraps another function to modify its behavior without changing its code. It is applied with the @ syntax."),
        ("Explain *args and **kwargs.",
         "positional, keyword, tuple, dictionary, variable",
         "*args collects extra positional arguments into a tuple and **kwargs collects extra keyword arguments into a dictionary, so a function can take a variable number of arguments."),
        ("What is a list comprehension?",
         "concise, list, loop, expression, condition",
         "A concise way to build a new list from a loop and an expression, with an optional condition, in a single line."),
        ("What is the difference between shallow copy and deep copy?",
         "nested, reference, deepcopy, independent",
         "A shallow copy copies the outer object but nested objects are still shared by reference. copy.deepcopy creates a fully independent copy including nested objects."),
        ("What is a generator and why use it?",
         "yield, lazy, memory, iterator",
         "A generator is a function that uses yield to produce values lazily, one at a time. It acts as an iterator and saves memory for large data."),
        ("What does the __init__ method do?",
         "constructor, object, initialize, attributes, self",
         "__init__ is the constructor that runs when an object is created. It uses self to initialize the object's attributes."),
        ("What is the GIL in Python?",
         "global interpreter lock, one thread, cpython, multiprocessing",
         "The Global Interpreter Lock in CPython lets only one thread execute Python bytecode at a time. For CPU-bound work, multiprocessing is used instead of threads."),
    ],
    "Django": [
        ("Explain the MVT architecture in Django.",
         "model, view, template, url",
         "Model handles the database, View contains the logic and handles requests, Template renders the HTML. URLs route requests to views."),
        ("What are migrations in Django?",
         "database, schema, makemigrations, migrate, models",
         "Migrations apply model changes to the database schema. makemigrations creates the migration files and migrate applies them."),
        ("What is the Django ORM?",
         "object relational mapper, queries, python, sql, model",
         "The ORM maps Python model classes to database tables so you can run queries in Python instead of writing raw SQL."),
        ("Difference between ForeignKey, OneToOneField and ManyToManyField?",
         "foreign key, unique, many, relationship",
         "ForeignKey is a many-to-one relationship. OneToOneField is like a ForeignKey with unique=True. ManyToManyField allows many objects on both sides."),
        ("What is middleware in Django?",
         "request, response, layer, global",
         "Middleware is a layer that processes every request before it reaches the view and every response before it goes back to the client, for example authentication and security."),
        ("Why is the CSRF token used in Django forms?",
         "cross site request forgery, token, post, security",
         "It protects against Cross Site Request Forgery. Django adds a unique token to POST forms and rejects requests without a valid one."),
        ("How do you pass data from a view to a template?",
         "context, dictionary, render, template",
         "Pass a context dictionary to render(). The keys become variables inside the template."),
        ("What is manage.py used for?",
         "command line, runserver, migrate, startapp, utility",
         "manage.py is a command-line utility for tasks like runserver, startapp, makemigrations and migrate."),
    ],
    "SQL": [
        ("Difference between DELETE, TRUNCATE and DROP?",
         "where, rollback, structure, table",
         "DELETE removes selected rows using WHERE and can be rolled back. TRUNCATE removes all rows but keeps the table structure. DROP removes the whole table including its structure."),
        ("What is a primary key?",
         "unique, null, identify, row, table",
         "A primary key uniquely identifies each row in a table. It must be unique and cannot be null."),
        ("INNER JOIN vs LEFT JOIN?",
         "matching, all rows, left table, null",
         "INNER JOIN returns only matching rows. LEFT JOIN returns all rows from the left table and NULL for unmatched right-side columns."),
        ("Difference between WHERE and HAVING?",
         "group by, aggregate, filter, rows",
         "WHERE filters rows before grouping. HAVING filters groups after GROUP BY and can use aggregate functions."),
        ("What is normalization?",
         "redundancy, normal form, tables, integrity",
         "Normalization organizes data into related tables to reduce redundancy and keep data integrity, following normal forms like 1NF, 2NF and 3NF."),
        ("What is an index and why use it?",
         "faster, search, column, performance",
         "An index on a column makes searching faster and improves query performance, but slows down inserts and updates slightly."),
        ("What is a foreign key?",
         "reference, primary key, another table, relationship, integrity",
         "A foreign key references the primary key of another table, creating a relationship and enforcing referential integrity."),
        ("Explain GROUP BY with an example.",
         "aggregate, count, group, column",
         "GROUP BY groups rows with the same column value so aggregate functions like COUNT or SUM can run per group, e.g. SELECT dept, COUNT(*) FROM emp GROUP BY dept."),
    ],
    "Testing": [
        ("Difference between implicit wait and explicit wait in Selenium?",
         "global, webdriverwait, condition, timeout",
         "Implicit wait is a global timeout applied to all element lookups. Explicit wait uses WebDriverWait with an expected condition for a specific element."),
        ("What are the locators available in Selenium?",
         "id, name, xpath, css selector, class name",
         "Selenium supports id, name, class name, tag name, link text, partial link text, CSS selector and XPath."),
        ("Difference between find_element and find_elements?",
         "nosuchelementexception, list, single, empty",
         "find_element returns a single element and raises NoSuchElementException if missing. find_elements returns a list, which is empty if nothing is found."),
        ("What is the Page Object Model?",
         "page, class, locators, reusable, maintainable",
         "POM creates one class per page holding its locators and actions, which makes test code reusable and maintainable."),
        ("Difference between smoke testing and regression testing?",
         "build, critical, existing, changes",
         "Smoke testing checks critical functions on a new build. Regression testing verifies that existing features still work after changes."),
        ("Explain the bug life cycle.",
         "new, assigned, fixed, retest, closed",
         "A bug is logged as New, Assigned to a developer, Fixed, then Retested by the tester and Closed if it passes, or reopened if it fails."),
        ("Difference between verification and validation?",
         "reviews, execution, requirements, right product",
         "Verification checks we are building the product right through reviews without running code. Validation checks we built the right product by executing it against requirements."),
        ("Difference between severity and priority?",
         "impact, urgency, business, fix",
         "Severity is the technical impact of the bug. Priority is the urgency, based on business needs, of fixing it."),
    ],
}


class Command(BaseCommand):
    help = "Load starter interview questions"

    def handle(self, *args, **options):
        created = 0
        for cat_name, items in DATA.items():
            category, _ = Category.objects.get_or_create(name=cat_name)
            for text, keywords, answer in items:
                _, was_created = Question.objects.get_or_create(
                    text=text,
                    defaults={"category": category, "keywords": keywords, "model_answer": answer},
                )
                created += was_created
        self.stdout.write(self.style.SUCCESS(f"Done. {created} new questions added."))
