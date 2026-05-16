import time

# Mock Redis class for demonstration
class MockRedis:
    def __init__(self):
        self.data = {}

    def get(self, key):
        return self.data.get(key)

    def set(self, key, value, ex=None):
        self.data[key] = value

redis = MockRedis()

def get_expensive_data(user_id):
    # Check cache first
    cached_data = redis.get(f"user:{user_id}")
    if cached_data:
        print("⚡ Cache Hit!")
        return cached_data

    print("🐢 Cache Miss! Fetching from DB...")
    time.sleep(2) # Simulate slow database call
    data = {"id": user_id, "name": f"User_{user_id}", "role": "Developer"}
    
    # Store in cache
    redis.set(f"user:{user_id}", data)
    return data

if __name__ == "__main__":
    print("First call (Slow):")
    print(get_expensive_data(1))
    
    print("\nSecond call (Fast):")
    print(get_expensive_data(1))
