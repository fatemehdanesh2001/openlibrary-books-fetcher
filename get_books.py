import requests
import csv

class OpenLibrary:
    """A class to fetch and filter books from OpenLibrary API"""
    
    @classmethod
    def fetch_books(cls, limit=50):
        """Fetch books from OpenLibrary API"""
        # تغییر مهم: به جای * از یه موضوع عمومی استفاده میکنیم
        url = "https://openlibrary.org/search.json"
        params = {
            'q': 'subject:fiction',  # تغییر این خط مهمه!
            'limit': limit,
            'fields': 'title,first_publish_year,author_name,publisher'
        }
        
        try:
            print(f"Connecting to {url}...")
            response = requests.get(url, params=params, timeout=10)
            print(f"Status code: {response.status_code}")
            
            response.raise_for_status()
            data = response.json()
            return data.get('docs', [])
        except Exception as e:
            print(f"Error fetching books: {e}")
            return []
    
    @classmethod
    def filter_books(cls, books, year_threshold=2000):
        """Filter books published after year_threshold"""
        filtered = []
        for book in books:
            year = book.get('first_publish_year')
            if year and isinstance(year, int) and year > year_threshold:
                filtered.append(book)
        return filtered
    
    @classmethod
    def save_to_csv(cls, books, filename='books_after_2000.csv'):
        """Save filtered books to CSV file"""
        if not books:
            print("No books to save")
            return False
        
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(['Title', 'Year', 'Author', 'Publisher'])
            
            for book in books:
                title = book.get('title', 'N/A')
                year = book.get('first_publish_year', 'N/A')
                author = book.get('author_name', ['N/A'])[0] if book.get('author_name') else 'N/A'
                publisher = book.get('publisher', ['N/A'])[0] if book.get('publisher') else 'N/A'
                
                writer.writerow([title, year, author, publisher])
        
        print(f"✓ Saved {len(books)} books to {filename}")
        return True
    
    @classmethod
    def run(cls):
        """Main method to execute the program"""
        print("=" * 60)
        print("OpenLibrary Books Fetcher".center(60))
        print("=" * 60)
        
        # Step 1: Fetch books
        print("Fetching 50 books from OpenLibrary...")
        books = cls.fetch_books(limit=50)
        
        if not books:
            print("❌ Failed to fetch books. The API might be down or query is invalid.")
            print("💡 Tip: Try changing the search query in the code.")
            return
        
        print(f"✓ Received {len(books)} books")
        
        # Step 2: Filter books
        print("Filtering books published after 2000...")
        filtered_books = cls.filter_books(books)
        print(f"✓ Found {len(filtered_books)} books after 2000")
        
        # Step 3: Save to CSV
        if filtered_books:
            cls.save_to_csv(filtered_books)
            
            # Show sample
            print("\n📚 Sample books:")
            for i, book in enumerate(filtered_books[:3]):
                title = book.get('title', 'N/A')
                year = book.get('first_publish_year', 'N/A')
                author = book.get('author_name', ['N/A'])[0] if book.get('author_name') else 'N/A'
                print(f"  {i+1}. {title} ({year}) - {author}")
        else:
            print("📭 No books found after 2000")
            
            # Show all books years for debugging
            print("\n📊 Sample of received books (any year):")
            for i, book in enumerate(books[:5]):
                title = book.get('title', 'N/A')
                year = book.get('first_publish_year', 'N/A')
                print(f"  {i+1}. {title} ({year})")
        
        print("\n" + "=" * 60)
        print("✅ Done! Check books_after_2000.csv".center(60))
        print("=" * 60)

if __name__ == "__main__":
    OpenLibrary.run()
    input("\nPress Enter to exit...")