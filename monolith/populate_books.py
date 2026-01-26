from books.models import Book, Category
import django
django.setup()

# Create categories first
programming_category, _ = Category.objects.get_or_create(
    name='Programming',
    defaults={'description': 'Programming and Software Development Books'}
)

javascript_category, _ = Category.objects.get_or_create(
    name='JavaScript',
    defaults={'description': 'JavaScript Programming Books'}
)

algorithms_category, _ = Category.objects.get_or_create(
    name='Algorithms',
    defaults={'description': 'Algorithms and Data Structures'}
)

# Sample books data
books_data = [
    {'title': 'Clean Code', 'author': 'Robert C. Martin', 'price': 32.00, 'stock': 10, 'category': programming_category, 'description': 'A Handbook of Agile Software Craftsmanship'},
    {'title': 'Design Patterns', 'author': 'Gang of Four', 'price': 45.00, 'stock': 8, 'category': programming_category, 'description': 'Elements of Reusable Object-Oriented Software'},
    {'title': 'The Pragmatic Programmer', 'author': 'Andrew Hunt', 'price': 40.00, 'stock': 12, 'category': programming_category, 'description': 'Your Journey to Mastery'},
    {'title': 'Introduction to Algorithms', 'author': 'Thomas H. Cormen', 'price': 65.00, 'stock': 5, 'category': algorithms_category, 'description': 'A comprehensive introduction to computer algorithms'},
    {'title': 'Head First Design Patterns', 'author': 'Eric Freeman', 'price': 38.00, 'stock': 15, 'category': programming_category, 'description': 'A Brain-Friendly Guide'},
    {'title': 'Refactoring', 'author': 'Martin Fowler', 'price': 42.00, 'stock': 9, 'category': programming_category, 'description': 'Improving the Design of Existing Code'},
    {'title': 'Python Crash Course', 'author': 'Eric Matthes', 'price': 30.00, 'stock': 20, 'category': programming_category, 'description': 'A Hands-On, Project-Based Introduction to Programming'},
    {'title': 'Effective Python', 'author': 'Brett Slatkin', 'price': 35.00, 'stock': 11, 'category': programming_category, 'description': 'Ways to Write Better Python'},
    {'title': 'JavaScript: The Good Parts', 'author': 'Douglas Crockford', 'price': 28.00, 'stock': 14, 'category': javascript_category, 'description': 'The Essential Guide to JavaScript'},
    {'title': "You Don't Know JS", 'author': 'Kyle Simpson', 'price': 25.00, 'stock': 18, 'category': javascript_category, 'description': 'Series on JavaScript'},
    {'title': 'Eloquent JavaScript', 'author': 'Marijn Haverbeke', 'price': 30.00, 'stock': 16, 'category': javascript_category, 'description': 'A Modern Introduction to Programming'},
    {'title': 'The Art of Computer Programming', 'author': 'Donald Knuth', 'price': 80.00, 'stock': 3, 'category': algorithms_category, 'description': 'Fundamental Algorithms'},
]

# Insert books
for book in books_data:
    Book.objects.get_or_create(
        title=book['title'],
        defaults={
            'author': book['author'],
            'price': book['price'],
            'stock': book['stock'],
            'category': book['category'],
            'description': book['description']
        }
    )

print(f"✅ Created {len(books_data)} books successfully!")
print(f"✅ Created {Category.objects.count()} categories")
