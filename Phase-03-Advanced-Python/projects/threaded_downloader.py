import threading
import requests
import time

def download_file(url, filename):
    print(f"Starting download: {filename}...")
    response = requests.get(url)
    with open(filename, "wb") as f:
        f.write(response.content)
    print(f"Finished download: {filename}")

def main():
    urls = [
        ("https://www.google.com", "google.html"),
        ("https://www.python.org", "python.html"),
        ("https://www.github.com", "github.html")
    ]
    
    threads = []
    start_time = time.time()
    
    for url, filename in urls:
        thread = threading.Thread(target=download_file, args=(url, filename))
        threads.append(thread)
        thread.start()
    
    for thread in threads:
        thread.join()
    
    end_time = time.time()
    print(f"\n✅ All downloads completed in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    main()
