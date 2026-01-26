#!/usr/bin/env python
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bookstore.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

django.setup()

from books.models import Book, Category

# Create categories
prog_cat, _ = Category.objects.get_or_create(name='Programming', defaults={'description': 'Programming Books'})
js_cat, _ = Category.objects.get_or_create(name='JavaScript', defaults={'description': 'JavaScript Books'})
algo_cat, _ = Category.objects.get_or_create(name='Algorithms', defaults={'description': 'Algorithms Books'})

books_list = [
    ('Clean Code', 'Robert C. Martin', 32.00, 10, prog_cat, 'Agile Software Craftsmanship'),
    ('Design Patterns', 'Gang of Four', 45.00, 8, prog_cat, 'Reusable Object-Oriented Software'),
    ('The Pragmatic Programmer', 'Andrew Hunt', 40.00, 12, prog_cat, 'Journey to Mastery'),
    ('Introduction to Algorithms', 'Thomas H. Cormen', 65.00, 5, algo_cat, 'Computer Algorithms'),
    ('Head First Design Patterns', 'Eric Freeman', 38.00, 15, prog_cat, 'Brain-Friendly Guide'),
    ('Refactoring', 'Martin Fowler', 42.00, 9, prog_cat, 'Improving Existing Code'),
    ('Python Crash Course', 'Eric Matthes', 30.00, 20, prog_cat, 'Project-Based Introduction'),
    ('Effective Python', 'Brett Slatkin', 35.00, 11, prog_cat, 'Writing Better Python'),
    ('JavaScript: The Good Parts', 'Douglas Crockford', 28.00, 14, js_cat, 'Essential Guide'),
    ('You Don\'t Know JS', 'Kyle Simpson', 25.00, 18, js_cat, 'JavaScript Series'),
    ('Eloquent JavaScript', 'Marijn Haverbeke', 30.00, 16, js_cat, 'Modern Introduction'),
    ('The Art of Computer Programming', 'Donald Knuth', 80.00, 3, algo_cat, 'Fundamental Algorithms'),
]

count = 0
for title, author, price, stock, category, desc in books_list:
    book, created = Book.objects.get_or_create(
        title=title,
        defaults={'author': author, 'price': price, 'stock': stock, 'category': category, 'description': desc}
    )
    if created:
        count += 1

print('=' * 60)
print('SUCCESS: Data populated successfully!')
print(f'Created {count} new books')
print(f'Total books: {Book.objects.count()}')
print(f'Total categories: {Category.objects.count()}')
print('=' * 60)
