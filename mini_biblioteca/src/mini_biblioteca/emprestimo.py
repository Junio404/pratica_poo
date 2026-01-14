class Emprestimo:
    def __init__(self, usuario, livro, ativo: bool = True):
        self.usuario = usuario
        self.livro = livro
        self.ativo = ativo