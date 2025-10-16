import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import pandas as pd

class SistemaAlunos:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Cadastro de Alunos")
        self.root.geometry("850x600")
        self.root.config(bg="#f0f4f7")

        self.df = pd.DataFrame(columns=["Nome", "Curso", "Idade", "Nota 1", "Nota 2", "Nota 3", "Média", "Situação"])

        self.frame_cadastro = tk.LabelFrame(root, text="Cadastro de Alunos", padx=10, pady=10, bg="#e9eff3", font=("Arial", 10, "bold"))
        self.frame_cadastro.pack(fill="x", padx=10, pady=5)

        tk.Label(self.frame_cadastro, text="Nome:", bg="#e9eff3").grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.entry_nome = tk.Entry(self.frame_cadastro, width=30)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=2, sticky="w")

        tk.Label(self.frame_cadastro, text="Curso:", bg="#e9eff3").grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.entry_curso = tk.Entry(self.frame_cadastro, width=30)
        self.entry_curso.grid(row=1, column=1, padx=5, pady=2, sticky="w")

        tk.Label(self.frame_cadastro, text="Idade:", bg="#e9eff3").grid(row=2, column=0, padx=5, pady=2, sticky="w")
        self.entry_idade = tk.Entry(self.frame_cadastro, width=10)
        self.entry_idade.grid(row=2, column=1, padx=5, pady=2, sticky="w")

        tk.Label(self.frame_cadastro, text="Nota 1:", bg="#e9eff3").grid(row=0, column=2, padx=5, pady=2, sticky="w")
        self.entry_nota1 = tk.Entry(self.frame_cadastro, width=10)
        self.entry_nota1.grid(row=0, column=3, padx=5, pady=2, sticky="w")

        tk.Label(self.frame_cadastro, text="Nota 2:", bg="#e9eff3").grid(row=1, column=2, padx=5, pady=2, sticky="w")
        self.entry_nota2 = tk.Entry(self.frame_cadastro, width=10)
        self.entry_nota2.grid(row=1, column=3, padx=5, pady=2, sticky="w")

        tk.Label(self.frame_cadastro, text="Nota 3:", bg="#e9eff3").grid(row=2, column=2, padx=5, pady=2, sticky="w")
        self.entry_nota3 = tk.Entry(self.frame_cadastro, width=10)
        self.entry_nota3.grid(row=2, column=3, padx=5, pady=2, sticky="w")

        tk.Button(self.frame_cadastro, text="Cadastrar Aluno", command=self.cadastrar_aluno, bg="#007acc", fg="white", font=("Arial", 9, "bold"), relief="raised", width=25).grid(row=3, column=0, columnspan=4, pady=10)

        self.frame_tabela = tk.LabelFrame(root, text="Lista de Alunos", padx=10, pady=10, bg="#e9eff3", font=("Arial", 10, "bold"))
        self.frame_tabela.pack(fill="both", expand=True, padx=10, pady=5)

        colunas = ("Nome", "Curso", "Idade", "Nota 1", "Nota 2", "Nota 3", "Média", "Situação")
        self.tabela = ttk.Treeview(self.frame_tabela, columns=colunas, show="headings", height=10)
        for col in colunas:
            self.tabela.heading(col, text=col)
            self.tabela.column(col, width=100, anchor="center")
        self.tabela.pack(fill="both", expand=True)

        self.frame_acoes = tk.LabelFrame(root, text="Ações do Sistema", padx=10, pady=10, bg="#e9eff3", font=("Arial", 10, "bold"))
        self.frame_acoes.pack(fill="x", padx=10, pady=5)

        botoes = [
            ("Filtrar por Média", self.filtrar_por_media, "#6c63ff"),
            ("Filtrar por Situação", self.filtrar_por_situacao, "#55efc4"),
            ("Salvar CSV", self.salvar_csv, "#00b894"),
            ("Carregar CSV", self.carregar_csv, "#0984e3"),
            ("Exportar Relatório", self.exportar_relatorio, "#fdcb6e"),
            ("Limpar Tabela", self.limpar_tabela, "#d63031")
        ]

        for texto, comando, cor in botoes:
            tk.Button(self.frame_acoes, text=texto, command=comando, bg=cor, fg="white", font=("Arial", 9, "bold"), relief="raised", width=15).pack(side="left", padx=5, pady=5)

    # Cadastra aluno, calcula média e define situação
    def cadastrar_aluno(self):
        nome = self.entry_nome.get().strip()
        curso = self.entry_curso.get().strip()
        idade = self.entry_idade.get().strip()
        n1 = self.entry_nota1.get().strip()
        n2 = self.entry_nota2.get().strip()
        n3 = self.entry_nota3.get().strip()

        if not nome or not idade or not curso or not n1 or not n2 or not n3:
            messagebox.showwarning("Aviso", "Preencha todos os campos!")
            return

        try:
            idade = int(idade)
            n1, n2, n3 = float(n1), float(n2), float(n3)
        except ValueError:
            messagebox.showerror("Erro", "Verifique: idade deve ser inteiro e notas numéricas!")
            return

        media = round((n1 + n2 + n3) / 3, 2)
        situacao = "Aprovado" if media >= 7 else "Reprovado"

        novo = pd.DataFrame([[nome, curso, idade, n1, n2, n3, media, situacao]], columns=self.df.columns)
        self.df = pd.concat([self.df, novo], ignore_index=True)
        self.atualizar_tabela()
        self.limpar_campos()

    # Atualiza a tabela da interface
    def atualizar_tabela(self, df=None):
        for item in self.tabela.get_children():
            self.tabela.delete(item)
        dados = df if df is not None else self.df
        for _, row in dados.iterrows():
            self.tabela.insert("", "end", values=list(row))

    # Limpa os campos de entrada
    def limpar_campos(self):
        for entry in [self.entry_nome, self.entry_curso, self.entry_idade, self.entry_nota1, self.entry_nota2, self.entry_nota3]:
            entry.delete(0, tk.END)

    # Limpa toda a tabela
    def limpar_tabela(self):
        self.df = pd.DataFrame(columns=self.df.columns)
        self.atualizar_tabela()

    # Filtra alunos com média acima de um valor informado
    def filtrar_por_media(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "Nenhum aluno cadastrado!")
            return
        media_str = simpledialog.askstring("Filtrar", "Mostrar alunos com média acima de qual valor?")
        if not media_str:
            return
        try:
            media = float(media_str)
        except ValueError:
            messagebox.showerror("Erro", "Digite um número válido!")
            return
        filtrado = self.df[self.df["Média"] > media]
        if filtrado.empty:
            messagebox.showinfo("Resultado", "Nenhum aluno acima dessa média.")
        else:
            self.atualizar_tabela(filtrado)
        self.df_filtrado = filtrado

    # Filtra alunos por situação (Aprovado/Reprovado)
    def filtrar_por_situacao(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "Nenhum aluno cadastrado!")
            return
        opcao = simpledialog.askstring("Filtrar", "Digite 'Aprovado' ou 'Reprovado':")
        if not opcao:
            return
        opcao = opcao.strip().lower()
        if opcao == "aprovado":
            filtrado = self.df[self.df["Situação"].str.contains("Aprovado")]
        elif opcao == "reprovado":
            filtrado = self.df[self.df["Situação"].str.contains("Reprovado")]
        else:
            messagebox.showerror("Erro", "Digite apenas 'Aprovado' ou 'Reprovado'!")
            return
        if filtrado.empty:
            messagebox.showinfo("Resultado", f"Nenhum aluno {opcao} encontrado.")
        else:
            self.atualizar_tabela(filtrado)
        self.df_filtrado = filtrado

    # Salva todos os dados em CSV
    def salvar_csv(self):
        if self.df.empty:
            messagebox.showwarning("Aviso", "Não há dados para salvar!")
            return
        caminho = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if caminho:
            self.df.to_csv(caminho, index=False)
            messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{caminho}")

    # Carrega dados de um CSV
    def carregar_csv(self):
        caminho = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not caminho:
            return
        self.df = pd.read_csv(caminho)
        self.atualizar_tabela()
        messagebox.showinfo("Sucesso", "Arquivo carregado com sucesso!")

    # Exporta os dados filtrados para CSV
    def exportar_relatorio(self):
        if not hasattr(self, "df_filtrado") or self.df_filtrado.empty:
            messagebox.showwarning("Aviso", "Nenhum filtro aplicado!")
            return
        caminho = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if caminho:
            self.df_filtrado.to_csv(caminho, index=False)
            messagebox.showinfo("Sucesso", f"Relatório exportado para:\n{caminho}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaAlunos(root)
    root.mainloop()
