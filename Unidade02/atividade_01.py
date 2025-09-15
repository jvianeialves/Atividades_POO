 class carro:
    def init(self, marca, modelo, ano, cor):
            self.marca = marca
            self.modelo = modelo
            self.ano = ano
            self.cor = cor

            carro_novo = carro("Toyota", "Hilux", 2009, "Branca")         
            antigo_carro = carro("Toyota", "Bandeirante", 1997, "Azul")

            print(f"\nMarca: {carro_novo}:()"marca", "modelo", "ano", "cor"")
            print(f"\nMarca:{antigo_carro}:()"marca", "modelo", "ano", "cor"")
            #print(f"Modelo: {carro_novo.modelo}")
            #print(f"Ano: {carro_novo.ano}")
            #print(f"Cor: {carro_novo.cor}")