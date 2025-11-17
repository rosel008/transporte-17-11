class Transporte:
    def __init__ (self, nome):
        self.nome = nome

    def mover(self):
        print('o transporte esta se movendo')

class Carro(Transporte):
    def mover(self):
        print(f'o {self.nome} esta rodando pela estrada')

class Moto(Transporte):
    def mover(self):
        print(f'a {self.nome} esta acelerando')

class Bicicleta(Transporte):
    def mover(self):
        print(f'a {self.nome} esta pedalando')


pessoas = [
    Carro('carro de dayson'),
    Moto('moto de rose'),
    Bicicleta('bicicleta de raissinha')
]


for Transporte in pessoas:
    Transporte.mover()