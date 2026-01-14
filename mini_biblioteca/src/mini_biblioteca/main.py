from mini_biblioteca.usuario import Usuario
from mini_biblioteca.livro import Livro
from mini_biblioteca.emprestimo import Emprestimo


def main():
    # Criar usuários
    usuario1 = Usuario("Alice", 1)
    usuario2 = Usuario("Bob", 2)

    # Criar livros
    livro1 = Livro("1984", "George Orwell", "L001")
    livro2 = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", "L002")

    # Realizar empréstimos
    emprestimo1 = Emprestimo(usuario1, livro1)
    emprestimo2 = Emprestimo(usuario2, livro2)

    # Exibir informações dos empréstimos
    print(f"Usuário: {emprestimo1.usuario.nome}, Livro: {emprestimo1.livro.titulo}, Ativo: {emprestimo1.ativo}")
    print(f"Usuário: {emprestimo2.usuario.nome}, Livro: {emprestimo2.livro.titulo}, Ativo: {emprestimo2.ativo}")
    
    
    
if __name__ == "__main__":
    main()