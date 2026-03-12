class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0   # jumlah pelanggan yang sudah dilayani

    def describe_restaurant(self):
        print("Nama Restoran :", self.restaurant_name)
        print("Jenis Masakan :", self.cuisine_type)

    def open_restaurant(self):
        print(self.restaurant_name, "sekarang buka!")

    # metode untuk mengatur jumlah pelanggan
    def set_number_served(self, number):
        self.number_served = number

    # metode untuk menambah jumlah pelanggan
    def increment_number_served(self, additional):
        self.number_served += additional


# membuat instance restoran
restaurant = Restaurant("Restoran Nusantara", "Indonesia")

# menampilkan jumlah pelanggan awal
print("Jumlah pelanggan yang telah dilayani:", restaurant.number_served)

# mengubah nilai jumlah pelanggan
restaurant.number_served = 10
print("Jumlah pelanggan setelah diubah:", restaurant.number_served)

# menggunakan metode set_number_served()
restaurant.set_number_served(25)
print("Jumlah pelanggan setelah menggunakan set_number_served:", restaurant.number_served)

# menambah jumlah pelanggan
restaurant.increment_number_served(15)
print("Jumlah pelanggan setelah ditambah:", restaurant.number_served)
