from locust import HttpUser, task


class Usuario(HttpUser):
    """
    Classe que define o comportamento do usuário para testes de carga.
    Herda de HttpUser para simular usuários fazendo requisições HTTP.
    """
    
    @task
    def index(self):
        """
        Tarefa que simula um usuário acessando a página inicial.
        Faz uma requisição GET para https://example.com
        """
        self.client.get("/")
    
    def on_start(self):
        """
        Método executado quando um usuário inicia a simulação.
        Pode ser usado para login ou configurações iniciais.
        """
        print("Usuário iniciou a simulação")
    
    def on_stop(self):
        """
        Método executado quando um usuário para a simulação.
        Pode ser usado para logout ou limpeza.
        """
        print("Usuário parou a simulação")
