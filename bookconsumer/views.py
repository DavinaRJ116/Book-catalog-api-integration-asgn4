import requests
from django.shortcuts import render, redirect

# Flask API base URL
API_URL = "http://127.0.0.1:5000/books/"

# -----------------------------
# List all books
# -----------------------------
def book_list(request):
    try:
        response = requests.get(API_URL)
        books = response.json()
    except Exception as e:
        books = []
        print("Error fetching books:", e)
    return render(request, 'bookconsumer/book_list.html', {'books': books})

# -----------------------------
# Add a new book
# -----------------------------
def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')

        if title and author and price:
            data = {
                'title': title,
                'author': author,
                'price': float(price)
            }
            try:
                response = requests.post(API_URL, json=data)
                if response.status_code == 201:
                    return redirect('book_list')
                else:
                    error_msg = f"Failed to add book. Status code: {response.status_code}"
            except Exception as e:
                error_msg = f"Error: {e}"
        else:
            error_msg = "All fields are required!"
        return render(request, 'bookconsumer/add_book.html', {'error': error_msg})

    return render(request, 'bookconsumer/add_book.html')

# -----------------------------
# Delete a book
# -----------------------------
def delete_book(request, id):
    try:
        requests.delete(f"{API_URL}{id}/")
    except Exception as e:
        print("Error deleting book:", e)
    return redirect('book_list')
