from books.models import Book, Category

# Create categories
prog_cat, created = Category.objects.get_or_create(
    name='Programming',
    defaults={'description': 'Programming and Software Development Books'}
)

js_cat, created = Category.objects.get_or_create(
    name='JavaScript',
    defaults={'description': 'JavaScript Programming Books'}
)

algo_cat, created = Category.objects.get_or_create(
    name='Algorithms',
    defaults={'description': 'Algorithms and Data Structures'}
)

# Sample books data
books_data = [
    {
        'title': 'Clean Code',
        'author': 'Robert C. Martin',
        'price': 32.00,
        'stock': 10,
        'category': prog_cat,
        'description': 'A Handbook of Agile Software Craftsmanship'
    },
    {
        'title': 'Design Patterns',
        'author': 'Gang of Four',
        'price': 45.00,
        'stock': 8,
        'category': prog_cat,
        'description': 'Elements of Reusable Object-Oriented Software'
    },
    {
        'title': 'The Pragmatic Programmer',
        'author': 'Andrew Hunt',
        'price': 40.00,
        'stock': 12,
        'category': prog_cat,
        'description': 'Your Journey to Mastery'
    },
    {
        'title': 'Introduction to Algorithms',
        'author': 'Thomas H. Cormen',
        'price': 65.00,
        'stock': 5,
        'category': algo_cat,
        'description': 'A comprehensive introduction to computer algorithms'
    },
    {
        'title': 'Head First Design Patterns',
        'author': 'Eric Freeman',
        'price': 38.00,
        'stock': 15,
        'category': prog_cat,
        'description': 'A Brain-Friendly Guide'
    },
    {
        'title': 'Refactoring',
        'author': 'Martin Fowler',
        'price': 42.00,
        'stock': 9,
        'category': prog_cat,
        'description': 'Improving the Design of Existing Code'
    },
    {
        'title': 'Python Crash Course',
        'author': 'Eric Matthes',
        'price': 30.00,
        'stock': 20,
        'category': prog_cat,
        'description': 'A Hands-On, Project-Based Introduction to Programming'
    },
    {
        'title': 'Effective Python',
        'author': 'Brett Slatkin',
        'price': 35.00,
        'stock': 11,
        'category': prog_cat,
        'description': 'Ways to Write Better Python'
    },
    {
        'title': 'JavaScript: The Good Parts',
        'author': 'Douglas Crockford',
        'price': 28.00,
        'stock': 14,
        'category': js_cat,
        'description': 'The Essential Guide to JavaScript'
    },
    {
        'title': "You Don't Know JS",
        'author': 'Kyle Simpson',
        'price': 25.00,
        'stock': 18,
        'category': js_cat,
        'description': 'Series on JavaScript'
    },
    {
        'title': 'Eloquent JavaScript',
        'author': 'Marijn Haverbeke',
        'price': 30.00,
        'stock': 16,
        'category': js_cat,
        'description': 'A Modern Introduction to Programming'
    },
    {
        'title': 'The Art of Computer Programming',
        'author': 'Donald Knuth',
        'price': 80.00,
        'stock': 3,
        'category': algo_cat,
        'description': 'Fundamental Algorithms'
    },
]

# Insert books
count = 0
for book_data in books_data:
    book, created = Book.objects.get_or_create(
        title=book_data['title'],
        defaults=book_data
    )
    if created:
        count += 1

print('=' * 50)
print('✅ Tạo dữ liệu sách thành công!')
print(f'✅ Tạo {count} cuốn sách mới')
print(f'✅ Tổng số sách: {Book.objects.count()}')
print(f'✅ Tổng số danh mục: {Category.objects.count()}')
print('=' * 50)
