# masala



class Oqituvchi:
    def __init__(self, ism, fan, tajriba_yili, oylik):
        self.ism = ism
        self.fan = fan
        self.tajriba_yili = tajriba_yili
        self.oylik = oylik

    def increase_salary(self, percent):
        self.oylik += self.oylik * percent / 100

    def get_info(self):
        return f"Ism: {self.ism}, Fan: {self.fan}, Tajriba: {self.tajriba_yili} yil, Oylik: {self.oylik}"


