class Smartphone:
    """Base class representing a smartphone"""
    
    def __init__(self, brand, model, storage, battery_life):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery_life = battery_life  # in hours
        self.is_powered_on = False
    
    def power_on(self):
        if not self.is_powered_on:
            self.is_powered_on = True
            print(f"{self.brand} {self.model} is now powered on! 📱")
        else:
            print("Phone is already on!")
    
    def power_off(self):
        if self.is_powered_on:
            self.is_powered_on = False
            print(f"{self.brand} {self.model} is now powered off.")
        else:
            print("Phone is already off!")
    
    def make_call(self, number):
        if self.is_powered_on:
            print(f"📞 Calling {number}...")
        else:
            print("Cannot make call - phone is powered off!")
    
    def get_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery_life}h"

# Inheritance Layer - Specialized Smartphone Types
class GamingPhone(Smartphone):
    """Specialized class for gaming smartphones"""
    
    def __init__(self, brand, model, storage, battery_life, refresh_rate, cooling_system):
        super().__init__(brand, model, storage, battery_life)
        self.refresh_rate = refresh_rate  # in Hz
        self.cooling_system = cooling_system
    
    def start_game(self, game_name):
        if self.is_powered_on:
            print(f"🎮 Starting {game_name} at {self.refresh_rate}Hz with {self.cooling_system} cooling!")
        else:
            print("Cannot start game - phone is powered off!")
    
    def get_info(self):  # Method overriding - polymorphism
        return f"{super().get_info()} | Refresh Rate: {self.refresh_rate}Hz | Cooling: {self.cooling_system}"

class CameraPhone(Smartphone):
    """Specialized class for camera-focused smartphones"""
    
    def __init__(self, brand, model, storage, battery_life, megapixels, zoom_level):
        super().__init__(brand, model, storage, battery_life)
        self.megapixels = megapixels
        self.zoom_level = zoom_level  # optical zoom
    
    def take_photo(self, mode="auto"):
        if self.is_powered_on:
            print(f"📸 Taking photo with {self.megapixels}MP camera at {self.zoom_level}x zoom in {mode} mode!")
        else:
            print("Cannot take photo - phone is powered off!")
    
    def get_info(self):  # Method overriding - polymorphism
        return f"{super().get_info()} | Camera: {self.megapixels}MP | Zoom: {self.zoom_level}x"

# Activity 2: Polymorphism Challenge with Vehicles
class Vehicle:
    """Base class for all vehicles"""
    
    def __init__(self, name, max_speed):
        self.name = name
        self.max_speed = max_speed
    
    def move(self):
        pass  # To be implemented by subclasses

class Car(Vehicle):
    def move(self):
        return f"🚗 {self.name} is driving at up to {self.max_speed} km/h!"

class Plane(Vehicle):
    def move(self):
        return f"✈️ {self.name} is flying at up to {self.max_speed} km/h!"

class Boat(Vehicle):
    def move(self):
        return f"🚢 {self.name} is sailing at up to {self.max_speed} km/h!"

class Bicycle(Vehicle):
    def move(self):
        return f"🚴 {self.name} is cycling at up to {self.max_speed} km/h!"

# Demonstration
if __name__ == "__main__":
    print("=== SMARTPHONE CLASS DEMONSTRATION ===")
    
    # Create different smartphone objects
    gaming_phone = GamingPhone("ROG", "Phone 6", 512, 8, 165, "Vapor Chamber")
    camera_phone = CameraPhone("iPhone", "15 Pro", 256, 12, 48, 5)
    
    print(gaming_phone.get_info())
    gaming_phone.power_on()
    gaming_phone.start_game("Call of Duty Mobile")
    
    print("\n" + camera_phone.get_info())
    camera_phone.power_on()
    camera_phone.take_photo("portrait")
    
    print("\n=== POLYMORPHISM CHALLENGE DEMONSTRATION ===")
    
    # Create different vehicle objects
    vehicles = [
        Car("Tesla Model S", 322),
        Plane("Boeing 747", 988),
        Boat("Speedboat", 120),
        Bicycle("Mountain Bike", 40)
    ]
    
    # Demonstrate polymorphism - same method, different behavior
    for vehicle in vehicles:
        print(vehicle.move())