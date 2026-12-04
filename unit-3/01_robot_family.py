class Battery:
    def __init__(self,capacity_mah):
        self.capacity_mah=capacity_mah
        self.charge=100
    def runtime(self,load_ma):
        return self.capacity_mah* self.charge/100/load_ma

class Robot:
    def __init__(self,name,battery):
        self.name=name
        self.battery=battery
    def report(self,load_ma):
        hours=self.battery.runtime(load_ma)
        return f"{self.name}: {hours:.2f} h at {load_ma} mA load"
r=Robot("Rover",Battery(10000))
print(r.report(5000))
r.battery.charge=50
