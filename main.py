import sqlite3
import os

# --- CAMADA DE DADOS (SQL) ---
def inicializar_banco():
    conexao = sqlite3.connect('estoque.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS produtos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            quantidade INTEGER NOT NULL,
            preco REAL NOT NULL
        )
    ''')
    conexao.commit()
    conexao.close()

# --- CAMADA DE LÓGICA (PYTHON) ---
def adicionar_produto(nome, qtd, preco):
    with sqlite3.connect('estoque.db') as conn:
        cursor = conn.cursor()
        cursor.execute('INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)', 
                       (nome, qtd, preco))
        conn.commit()

def listar_produtos():
    with sqlite3.connect('estoque.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM produtos')
        return cursor.fetchall()

def deletar_produto(id_produto):
    with sqlite3.connect('estoque.db') as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM produtos WHERE id = ?', (id_produto,))
        conn.commit()

# --- CAMADA DE INTERFACE ---
def menu():
    inicializar_banco()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=== SISTEMA DE ESTOQUE PROFISSIONAL ===")
        print("1. Cadastrar Produto")
        print("2. Listar Estoque")
        print("3. Excluir Produto")
        print("4. Sair")
        
        opcao = input("\nEscolha uma opção: ")

        if opcao == '1':
            nome = input("Nome do produto: ")
            qtd = int(input("Quantidade inicial: "))
            preco_input = input("Preço unitário: ").replace(',', '.')
            preco = float(preco_input)
            adicionar_produto(nome, qtd, preco)
            print("\n✅ Produto cadastrado!")
            input("\nPressione Enter para continuar...")
        
        elif opcao == '2':
            produtos = listar_produtos()
            print("\nID | PRODUTO | QTD | PREÇO")
            print("-" * 30)
            for p in produtos:
                print(f"{p[0]} | {p[1]} | {p[2]} | R$ {p[3]:.2f}")
            input("\nPressione Enter para continuar...")

        elif opcao == '3':
            id_excluir = input("Digite o ID do produto que deseja excluir: ")
            deletar_produto(id_excluir)
            print(f"\n🗑️ Produto ID {id_excluir} removido!")
            input("\nPressione Enter para continuar...")
            
        elif opcao == '4':
            print("Encerrando sistema...")
            break

if __name__ == "__main__":
    menu()