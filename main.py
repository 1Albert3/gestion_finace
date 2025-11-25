import tkinter as tk
from tkinter import ttk, messagebox
import database as db

class LoginFrame(tk.Frame):
    def __init__(self, master, on_login_success):
        super().__init__(master)
        self.on_login_success = on_login_success
        self.pack(fill="both", expand=True)
        
        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self)
        frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(frame, text="Groupe Finance", font=("Helvetica", 24, "bold")).pack(pady=20)
        
        tk.Label(frame, text="Identifiant").pack(anchor="w")
        self.username_entry = tk.Entry(frame)
        self.username_entry.pack(fill="x", pady=5)
        
        tk.Label(frame, text="Mot de passe").pack(anchor="w")
        self.password_entry = tk.Entry(frame, show="*")
        self.password_entry.pack(fill="x", pady=5)
        
        tk.Button(frame, text="Se connecter", command=self.login, bg="#007bff", fg="white").pack(pady=20, fill="x")

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        user = db.authenticate_user(username, password)
        
        if user:
            self.on_login_success(user)
        else:
            messagebox.showerror("Erreur", "Identifiant ou mot de passe incorrect")

class DashboardFrame(tk.Frame):
    def __init__(self, master, user, on_logout):
        super().__init__(master)
        self.user = user
        self.on_logout = on_logout
        self.pack(fill="both", expand=True)
        
        self.create_widgets()
        self.refresh_data()

    def create_widgets(self):
        # Header
        header = tk.Frame(self, bg="#f8f9fa", height=60)
        header.pack(fill="x")
        
        tk.Label(header, text=f"Bienvenue, {self.user['username']} ({self.user['role']})", 
                 bg="#f8f9fa", font=("Helvetica", 12)).pack(side="left", padx=20, pady=15)
        
        tk.Button(header, text="Déconnexion", command=self.on_logout).pack(side="right", padx=20, pady=10)

        # Main Content
        content = tk.Frame(self, padx=20, pady=20)
        content.pack(fill="both", expand=True)

        # KPI Cards
        kpi_frame = tk.Frame(content)
        kpi_frame.pack(fill="x", pady=(0, 20))
        
        self.create_kpi_card(kpi_frame, "Solde Actuel", "balance_label", "#28a745")
        self.create_kpi_card(kpi_frame, "Total Entrées", "entries_label", "#17a2b8")
        self.create_kpi_card(kpi_frame, "Total Sorties", "exits_label", "#dc3545")

        # Notebook for tabs
        self.notebook = ttk.Notebook(content)
        self.notebook.pack(fill="both", expand=True)
        
        # Transactions Tab
        self.transactions_frame = tk.Frame(self.notebook)
        self.notebook.add(self.transactions_frame, text="Historique")
        self.create_transactions_view(self.transactions_frame)

        # Add Transaction Tab (Only for Treasurers)
        if self.user['role'] == 'TRESORIER':
            self.add_transaction_frame = tk.Frame(self.notebook)
            self.notebook.add(self.add_transaction_frame, text="Nouvelle Opération")
            self.create_add_transaction_view(self.add_transaction_frame)

        # User Management Tab (Only for Admin)
        if self.user['role'] == 'ADMIN':
            self.users_frame = tk.Frame(self.notebook)
            self.notebook.add(self.users_frame, text="Gestion Utilisateurs")
            self.create_users_view(self.users_frame)

    def create_kpi_card(self, parent, title, attr_name, color):
        card = tk.Frame(parent, bg="white", bd=1, relief="solid")
        card.pack(side="left", fill="x", expand=True, padx=5)
        
        tk.Label(card, text=title, bg="white", fg="#6c757d").pack(pady=(10, 5))
        label = tk.Label(card, text="0.00 €", bg="white", font=("Helvetica", 18, "bold"), fg=color)
        label.pack(pady=(0, 10))
        setattr(self, attr_name, label)

    def create_transactions_view(self, parent):
        columns = ("ID", "Date", "Type", "Montant", "Motif", "Auteur")
        self.tree = ttk.Treeview(parent, columns=columns, show="headings")
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100)
        
        self.tree.pack(fill="both", expand=True, pady=10)
        
        btn_refresh = tk.Button(parent, text="Actualiser", command=self.refresh_data)
        btn_refresh.pack(pady=5)

    def create_add_transaction_view(self, parent):
        form_frame = tk.Frame(parent)
        form_frame.pack(pady=20)
        
        tk.Label(form_frame, text="Type d'opération").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.type_var = tk.StringVar(value="ENTREE")
        tk.OptionMenu(form_frame, self.type_var, "ENTREE", "SORTIE").grid(row=0, column=1, padx=5, pady=5, sticky="w")
        
        tk.Label(form_frame, text="Montant").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.amount_entry = tk.Entry(form_frame)
        self.amount_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")
        
        tk.Label(form_frame, text="Motif").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.desc_entry = tk.Entry(form_frame, width=40)
        self.desc_entry.grid(row=2, column=1, padx=5, pady=5, sticky="w")
        
        tk.Button(form_frame, text="Enregistrer", command=self.submit_transaction, bg="#28a745", fg="white").grid(row=3, column=0, columnspan=2, pady=20)

    def create_users_view(self, parent):
        # List Users
        columns = ("ID", "Nom", "Rôle")
        self.users_tree = ttk.Treeview(parent, columns=columns, show="headings")
        
        for col in columns:
            self.users_tree.heading(col, text=col)
        
        self.users_tree.pack(fill="both", expand=True, pady=10)
        
        # Add User Form
        add_frame = tk.LabelFrame(parent, text="Ajouter un utilisateur", padx=10, pady=10)
        add_frame.pack(fill="x", pady=10)
        
        tk.Label(add_frame, text="Nom").grid(row=0, column=0, padx=5)
        self.new_user_name = tk.Entry(add_frame)
        self.new_user_name.grid(row=0, column=1, padx=5)
        
        tk.Label(add_frame, text="Mot de passe").grid(row=0, column=2, padx=5)
        self.new_user_pass = tk.Entry(add_frame)
        self.new_user_pass.grid(row=0, column=3, padx=5)
        
        tk.Label(add_frame, text="Rôle").grid(row=0, column=4, padx=5)
        self.new_user_role = tk.StringVar(value="TRESORIER")
        tk.OptionMenu(add_frame, self.new_user_role, "TRESORIER", "SG", "ADMIN").grid(row=0, column=5, padx=5)
        
        tk.Button(add_frame, text="Ajouter", command=self.add_user).grid(row=0, column=6, padx=10)
        
        # Delete User
        del_frame = tk.Frame(parent)
        del_frame.pack(fill="x", pady=5)
        tk.Button(del_frame, text="Supprimer l'utilisateur sélectionné", command=self.delete_user, bg="#dc3545", fg="white").pack()

    def refresh_data(self):
        # Refresh KPIs
        balance = db.get_balance()
        entries = db.get_total_entries()
        exits = db.get_total_exits()
        
        self.balance_label.config(text=f"{balance:.2f} €")
        self.entries_label.config(text=f"{entries:.2f} €")
        self.exits_label.config(text=f"{exits:.2f} €")
        
        # Refresh Transactions
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        transactions = db.get_transactions()
        for t in transactions:
            self.tree.insert("", "end", values=(t['id'], t['date'], t['type'], f"{t['amount']:.2f}", t['description'], t['username']))

        # Refresh Users (if Admin)
        if self.user['role'] == 'ADMIN':
            for item in self.users_tree.get_children():
                self.users_tree.delete(item)
            
            users = db.get_users()
            for u in users:
                self.users_tree.insert("", "end", values=(u['id'], u['username'], u['role']))

    def submit_transaction(self):
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                raise ValueError("Le montant doit être positif")
            
            db.add_transaction(self.type_var.get(), amount, self.desc_entry.get(), self.user['id'])
            
            self.amount_entry.delete(0, "end")
            self.desc_entry.delete(0, "end")
            messagebox.showinfo("Succès", "Opération enregistrée")
            self.refresh_data()
            self.notebook.select(self.transactions_frame) # Switch to history tab
            
        except ValueError as e:
            messagebox.showerror("Erreur", "Montant invalide")

    def add_user(self):
        username = self.new_user_name.get()
        password = self.new_user_pass.get()
        role = self.new_user_role.get()
        
        if username and password:
            if db.add_user(username, password, role):
                messagebox.showinfo("Succès", "Utilisateur créé")
                self.new_user_name.delete(0, "end")
                self.new_user_pass.delete(0, "end")
                self.refresh_data()
            else:
                messagebox.showerror("Erreur", "Ce nom d'utilisateur existe déjà")
        else:
            messagebox.showerror("Erreur", "Veuillez remplir tous les champs")

    def delete_user(self):
        selected = self.users_tree.selection()
        if selected:
            user_id = self.users_tree.item(selected[0])['values'][0]
            if user_id == self.user['id']:
                messagebox.showerror("Erreur", "Vous ne pouvez pas vous supprimer vous-même")
                return
            
            if messagebox.askyesno("Confirmation", "Voulez-vous vraiment supprimer cet utilisateur ?"):
                db.delete_user(user_id)
                self.refresh_data()
        else:
            messagebox.showerror("Erreur", "Veuillez sélectionner un utilisateur")

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Groupe Finance - Gestion de Trésorerie")
        self.geometry("1000x700")
        
        self.current_frame = None
        self.show_login()

    def show_login(self):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = LoginFrame(self, self.show_dashboard)

    def show_dashboard(self, user):
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = DashboardFrame(self, user, self.show_login)

if __name__ == "__main__":
    # Ensure DB is initialized
    db.init_db()
    app = App()
    app.mainloop()
