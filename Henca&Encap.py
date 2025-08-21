# -----------------------------
# Atividade 1: Super-Herói com herança e encapsulamento
# -----------------------------

class SuperHero:
    def __init__(self, nome, poder, energia):
        self.nome = nome
        self._poder = poder          # atributo protegido (convenção)
        self.__energia = energia     # atributo privado (encapsulado)

    def apresentar(self):
        print(f"Eu sou {self.nome}, meu poder é {self._poder}!")

    def usar_poder(self):
        if self.__energia >= 10:
            print(f"{self.nome} usa {self._poder}!")
            self.__energia -= 10
        else:
            print(f"{self.nome} está sem energia!")

    def recarregar(self, quantidade):
        self.__energia += quantidade
        print(f"{self.nome} recarregou para {self.__energia} de energia.")

    def ver_energia(self):
        return self.__energia


class Voador(SuperHero):
    def usar_poder(self):
        if self.ver_energia() >= 15:
            print(f"{self.nome} voa pelos céus! ✈️")
            # Diminuir energia usando método interno da classe
            self._SuperHero__energia -= 15  # acesso ao atributo privado via name mangling
        else:
            print(f"{self.nome} não tem energia suficiente para voar.")

# -----------------------------
# Atividade 2: Veículos com polimorfismo
# -----------------------------

class Veiculo:
    def move(self):
        print("Veículo está se movendo...")

class Carro(Veiculo):
    def move(self):
        print("Dirigindo 🚗")

class Aviao(Veiculo):
    def move(self):
        print("Voando ✈️")

class Barco(Veiculo):
    def move(self):
        print("Navegando 🚤")

class Trem(Veiculo):
    def move(self):
        print("Andando nos trilhos 🚆")

# -----------------------------
# Função principal para testar
# -----------------------------

def main():
    print("=== Testando Super-Heróis ===")
    ironman = SuperHero("Homem de Ferro", "Explosão de Energia", 50)
    supergirl = Voador("Supergirl", "Super voo", 40)

    ironman.apresentar()
    ironman.usar_poder()
    ironman.recarregar(20)
    print(f"Energia atual do {ironman.nome}: {ironman.ver_energia()}")

    print()

    supergirl.apresentar()
    supergirl.usar_poder()
    print(f"Energia atual da {supergirl.nome}: {supergirl.ver_energia()}")

    print("\n=== Testando Veículos com Polimorfismo ===")
    veiculos = [Carro(), Aviao(), Barco(), Trem()]
    for v in veiculos:
        v.move()

if __name__ == "__main__":
    main()
