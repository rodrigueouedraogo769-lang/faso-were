try:
    import tkinter as tk
except:
   tk = None 
from flask import Flask
app = Flask(__name__)
@app.route("/")
def accueil():
    return """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
    <meta charset="UTF-8">
    <title>FASO WÈRÈ</title>
    <style>
    *{margin:0;padding:0;box-sizing:border-box;font-family:Arial}
    body{background:#FFF8E7;display:flex}
    .side{width:230px;background:#FFFBF0;padding:18px;min-height:100vh}
    .logo{font-size:28px;font-weight:900;color:#0A2540}
    .logo span{font-size:12px;color:#2E9E5B;display:block}
    .menu a{display:block;padding:11px;border-radius:12px;text-
    decoration:none;color:#0A2540;margin-top:4px}
    .menu a.active{background:#DFF5E3;font-weight:700}
    .main{flex:1;padding:18px}
    .top{display:flex;justify-content:space-between;align-items:center}
    .top h1{font-size:30px}
    .btn{background:#0A9A4A;color:white;border:none;padding:10px 16px;border-radius:10px;font-
    weight:700}
    .cards{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px;margin-top:16px}
    .card{background:white;padding:16px;border-radius:14px}
    .card h2{font-size:26px;margin:6px 0}
    .box{background:white;border-radius:16px;padding:16px;margin-top:14px}
    .row{display:flex;gap:12px}
    .row .box{flex:1}
    .objectif{background:#A8E6A1;padding:14px;border-radius:14px;margin-top:18px}
    </style>
    </head><link rel="icon" href="/static/favicon.png">
    <body>
    <div class="side">
    <div class="logo">FASO<span>WÈRÈ</span></div>
    <div class="menu">
    <a class="active" href="/">Accueil</a>
    <a href="/animaux">Mes animaux</a>
    <a href="/reproduction">Reproduction</a>
    <a href="/sante">Sante</a>
    <a href="/alimentation">Alimentation</a>
    <a href="/production">Production</a>
    <a href="/finances">Finances</a>
    <a href="/inventaire">Inventaire</a>
    <a href="/rapports">Rapports</a>
    <a href="/parametres">Parametres</a>
    </div>
    <div class="objectif">
    <b>Objectif Juin</b>
    <p>Atteindre 95% de natalite</p>
    <div style="background:white;height:10px;border-radius:10px;margin:8px 0">
    <div style="background:#0A9A4A;width:78%;height:10px;border-radius:10px"></div>
    </div>
    <b>78%</b><br><br>
    <a href="/rapports"><button class="btn">Voir le rapport</button></a>
    </div>
    <p style="margin-top:18px"><b>Drigo</b><br>Administrateur</p>
    </div>
    <div class="main">
    <div class="top">
    <div>
    <h1>Bonjour Drigo</h1>
    <p>Voici l'evolution de votre elevage - Janvier a Juin 2024</p>
    1/3</div>
    <div>
    <a href="/animaux"><button class="btn">+ Ajouter</button></a>
    </div>
    </div>
    <div class="cards">
    <div class="card">Effectif total<h2>1 248</h2><span style="color:green">+12,4%</span> vs
    Jan</div>
    <div class="card">Naissances (Juin)<h2>186</h2><span style="color:green">+18,2%</span> vs
    Mai</div>
    <div class="card">Revenu total<h2>4 850 000 F</h2><span style="color:green">+9,7%</span> vs
    Mai</div>
    <div class="card">Taux de mortalite<h2>2,1%</h2><span style="color:red">-0,8%</span> vs
    Mai</div>
    </div>
    <div class="box">
    <h3>NATALITE vs MORTALITE - Nombre d'animaux par mois</h3>
    <p>Natalite : 95 - 186 | Mortalite : 18 - 9</p>
    <svg width="100%" height="160" viewBox="0 0 600 160">
    <polyline points="0,80 100,65 200,55 300,45 400,35 500,20" fill="none" stroke="#2ECC71"
    stroke-width="3"/>
    <polyline points="0,120 100,125 200,130 300,135 400,140 500,145" fill="none" stroke="#FF6B6B"
    stroke-width="3"/>
    </svg>
    <p>Jan - Fev - Mar - Avr - Mai - Juin</p>
    <p><b>+95,8% Natalite | -50% Mortalite</b></p>
    </div>
    <div class="row">
    <div class="box">
    <h3>VENTES vs DEPENSES</h3>
    <p>Ventes : 0,9M - 1,95M | Depenses : 0,7M - 1,20M</p>
    <svg width="100%" height="140" viewBox="0 0 600 140">
    <polyline points="0,90 100,75 200,65 300,50 400,35 500,20" fill="none" stroke="#2E86DE"
    stroke-width="3"/>
    <polyline points="0,100 100,90 200,85 300,75 400,65 500,55" fill="none" stroke="#F39C12"
    stroke-width="3"/>
    </svg>
    <p><b>+116,7% Ventes | +71,4% Depenses</b></p>
    </div>
    <div class="box">
    <h3>PRODUCTION Oeufs Lait Viande</h3>
    <p>Oeufs : 9 800 | Lait : 6 400 L | Viande : 2 850 kg</p>
    <svg width="100%" height="140" viewBox="0 0 600 140">
    <polyline points="0,80 100,70 200,60 300,50 400,40 500,25" fill="none" stroke="#F1C40F"
    stroke-width="3"/>
    <polyline points="0,100 100,90 200,80 300,70 400,60 500,50" fill="none" stroke="#2E86DE"
    stroke-width="3"/>
    <polyline points="0,125 100,120 200,115 300,110 400,105 500,95" fill="none" stroke="#8B5A2B"
    stroke-width="3"/>
    </svg>
    <p>Oeufs +88,5% | Lait +100% | Viande +137,5%</p>
    </div>
    </div>
    <p style="margin-top:12px;color:#888">Donnees mises a jour aujourd'hui a 08:42 - FASO WÈRÈ
    PRO 2024</p>
    </div>
    </body>
    </html>
    """
@app.route("/animaux")
def animaux():
    return "<h1>MES ANIMAUX</h1><p>Poules : 50 | Vaches : 10</p><a href='/'>Retour</a>"
@app.route("/reproduction")
def reproduction():
    return "<h1>REPRODUCTION</h1><p>Naissances Juin : 186</p><a href='/'>Retour</a>"
@app.route("/sante")
def sante():
    return "<h1>SANTE ANIMALE</h1><p>Vaccin : Fait</p><a href='/'>Retour</a>"
@app.route("/alimentation")
def alimentation():
    return "<h1>ALIMENTATION</h1><p>Aliment : 5 sacs</p><a href='/'>Retour</a>"
@app.route("/production")
def production():
    return "<h1>PRODUCTION</h1><p>Oeufs : 9 800</p><a href='/'>Retour</a>"
@app.route("/finances")
def finances():
    return "<h1>FINANCES</h1><p>Ventes : 1 950 000 F</p><a href='/'>Retour</a>"
@app.route("/inventaire")
def inventaire():
    return "<h1>INVENTAIRE</h1><p>Aliment : 5 sacs</p><a href='/'>Retour</a>"
@app.route("/rapports")
def rapports():
    return "<h1>RAPPORTS</h1><p>Rapport Janvier a Juin 2024</p><a href='/'>Retour</a>"
@app.route("/parametres")
def parametres():
    return "<h1>PARAMETRES</h1><p>Administrateur : Drigo</p><a href='/'>Retour</a>"
if __name__ == "__main__":
   app.run(debug=True)








try:
    from tkinter import ttk, messagebox, filedialog
except:
   ttk = None
   messagebox = None
   filedialog = None 
from datetime import date
#Graphiques Tkinter / Matplotlib : natalité, mortalité, ventes, dépenses et production.
#import matplotlib.pyplot as plt
#from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
def show_rapports_design(self):
    win = tk.Toplevel(self.root)
    win.title("DRIGO - Rapports")
    win.geometry("900x1100")
     
    plt.style.use('ggplot')
    mois = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin","Juil", "Août", "Sep", "Oct", "Nov", "Déc" ]
# 1. NATALITÉ vs MORTALITÉ
    fig1, ax1 = plt.subplots(figsize=(9, 2), facecolor='#FFF8E7')
    ax1.set_facecolor('#FFF8E7')
    naissances = [5, 8, 12, 7, 10, 15, 18, 14, 11, 9, 13, 20]
    mortalites = [1, 0, 2, 1, 0, 1, 2, 1, 0, 1, 1, 0]
    ax1.plot(mois, naissances, marker='o', linewidth=3,
    color='#2E9E5B', label="Naissances")
    ax1.plot(mois, mortalites, marker='s', linewidth=3,
    color='#E74C3C', label="Mortalité")
    ax1.set_title("NATALITÉ vs MORTALITÉ - Année complète",
    fontsize=13, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    canvas1 = FigureCanvasTkAgg(fig1, master=win)
    canvas1.draw()
    canvas1.get_tk_widget().pack(pady=10, padx=15, fill='x')
# 2. VENTES vs DÉPENSES
    fig2, ax2 = plt.subplots(figsize=(9, 2), facecolor='#EAF6FF')
    ax2.set_facecolor('#EAF6FF')
    ventes = [10000, 15000, 12000, 20000, 18000, 25000,
    28000, 22000, 30000, 35000, 32000, 40000]
    depenses = [8000, 9000, 11000, 10000, 12000, 13000,
    14000, 12000, 15000, 16000, 15000, 18000]
    ax2.plot(mois, ventes, marker='o', linewidth=3,
    color='#1A73E8', label="Ventes")
    ax2.plot(mois, depenses, marker='s', linewidth=3,
    color='#FF7A00', label="Dépenses")
    ax2.set_title("VENTES vs DÉPENSES - Année complète",
    fontsize=13, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    canvas2 = FigureCanvasTkAgg(fig2, master=win)
    canvas2.draw()
    canvas2.get_tk_widget().pack(pady=10, padx=15, fill='x')
# 3. PRODUCTION
    fig3, ax3 = plt.subplots(figsize=(9, 2), facecolor='#F0FFF0')
    ax3.set_facecolor('#F0FFF0')
    oeufs = [120, 150, 180, 200, 210, 250,
    280, 260, 300, 320, 350, 400]
    lait = [30, 35, 40, 45, 50, 55, 60, 58, 65, 70, 75, 80]
    viande = [0, 5, 10, 8, 12, 15, 20, 18, 22, 25, 30, 35]
    ax3.plot(mois, oeufs, marker='o', linewidth=3,
    color='#FFC107', label="Oeufs")
    ax3.plot(mois, lait, marker='o', linewidth=3,
    color='#00BCD4', label="Lait (L)")
    ax3.plot(mois, viande, marker='o', linewidth=3,
    color='#8D6E63', label="Viande (Kg)")
    ax3.set_title("PRODUCTION - Année complète",
    fontsize=13, fontweight='bold')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    canvas3 = FigureCanvasTkAgg(fig3, master=win)
    canvas3.draw()
    canvas3.get_tk_widget().pack(fill='x', padx=15, pady=10)

class DummyDB:
    def __getattr__(self, name):
        def _m(*a, **k):
            if name == "alerts":
                return ([], [])
            if name == "dashboard":
                return {"Total animaux": 120, "poulet": 80, "Lapin": 40, "ventes": 50000}
            return []
        return _m

db = DummyDB()     
#from drigo.database import Database
#from drigo.reports import export_pdf
def export_pdf():
    from fpdf import FPDF
    from tkinter import filedialog, messagebox
    fichier = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("Fichier PDF", "*.pdf")],
        title="Enregistrer le rapport PDF"a
)
if not fichier:
    pdf = FPDF()
pdf.add_page()
pdf.set_font("helvetica", "B", 16)
pdf.cell(0, 10, "FASO WÈRÈ", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.set_font("helvetica", "", 12)
pdf.cell(0, 10, "Rapport de gestion", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.ln(10)
pdf.multi_cell(0, 8, "Rapport exporte depuis l'application.\\nDevise : FCFA")
pdf.output(fichier)
messagebox.showinfo("PDF", "Rapport PDF exporte avec succes !")

#db = Database()

# Tkinter fournit une version ordinateur immédiatement.
# Pour Android, utiliser l'interface Kivy décrite dans README.md.

ROOT_BG = "#F1F5F9"
GREEN = "#14532D"

class DrigoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FASO WÈRÈ")
        self.root.geometry("1250x780")
        self.root.minsize(950, 620)
        self.root.configure(bg=ROOT_BG)
        self.user = None
        self.login_screen()
    def login_screen(self):  

        for w in self.root.winfo_children():
            w.destroy()
        box = tk.Frame(self.root, bg=GREEN, padx=45, pady=35)
        box.place(relx=.5, rely=.5, anchor="center")
        tk.Label(box, text="FASO WÈRÈ", font=("Arial", 24, "bold"),
                 fg="white", bg=GREEN).pack(pady=12)
        tk.Label(box, text="Identifiant", fg="white", bg=GREEN).pack(anchor="w")
        self.username = tk.Entry(box, font=("Arial", 12), width=28)
        self.username.pack(pady=6)
        tk.Label(box, text="Mot de passe", fg="white", bg=GREEN).pack(anchor="w")
        self.password = tk.Entry(box, show="*", font=("Arial", 12), width=28)
        self.password.pack(pady=6)
        tk.Button(box, text="SE CONNECTER", command=self.login,
                  bg="#22C55E", fg="white", font=("Arial", 11, "bold"),
                  width=22).pack(pady=15)
        tk.Label(box, text="Première connexion : admin / Drigo@2026",
                 fg="#DCFCE7", bg=GREEN).pack()

    def login(self):
        if self.username.get().strip() == "admin" and self.password.get() == "Drigo@2026":  
            self.user = {"username": "admin", "role": "admin"}
            self.home()
        else:
            messagebox.showerror("Connexion", "Identifiant ou mot de passe incorrect.")
            return
    
        

    def home(self):
        for w in self.root.winfo_children():
            w.destroy()
        header = tk.Frame(self.root, bg=GREEN, height=65)
        header.pack(fill="x")
        tk.Label(header, text="FASO WÈRÈ",
                 bg=GREEN, fg="white", font=("Arial", 20, "bold")).pack(side="left", padx=20, pady=14)
        tk.Label(header, text=f"{self.user['username']} · {self.user['role']}",
                 bg=GREEN, fg="white").pack(side="right", padx=20)
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=12, pady=12)
        self.build_dashboard()
        self.build_data_tab("Lots", "lots", [
            ("Nom du lot","name","text"),("Espèce","species","text"),
            ("Race","breed","text"),("Type/objectif","purpose","text"),
            ("Effectif initial","initial_count","int"),("Date d'arrivée","entry_date","date"),
            ("Emplacement","location","text"),("Notes","notes","text")
        ], ["id","name","species","breed","purpose","initial_count","entry_date","location","notes"])
        self.build_data_tab("Animaux individuels", "animals", [
            ("Identifiant/boucle","tag","text"),("Nom","name","text"),
            ("Espèce","species","text"),("Race","breed","text"),
            ("Sexe","sex","text"),("Date naissance","birth_date","date_optional"),
            ("Date arrivée","arrival_date","date"),("ID lot (facultatif)","lot_id","int_optional"),
            ("Statut","status","text"),("Notes","notes","text")
        ], ["id","tag","name","species","breed","sex","birth_date","arrival_date","lot_id","status","notes"])
        self.build_data_tab("Reproduction", "reproduction", [
            ("Espèce","species","text"),("Femelle (ID)","female_tag","text"),
            ("Mâle (ID)","male_tag","text"),("Date accouplement","mating_date","date"),
            ("Date prévue","expected_date","date_optional"),("Date réelle","actual_date","date_optional"),
            ("Nombre petits","offspring","int_optional"),("Notes","notes","text")
        ], ["id","species","female_tag","male_tag","mating_date","expected_date","actual_date","offspring","notes"])
        self.build_data_tab("Santé / vaccinations", "health", [
            ("Animal ou lot","subject","text"),("Espèce","species","text"),
            ("Traitement/vaccin","treatment","text"),("Catégorie","category","text"),
            ("Date rappel prévue","due_date","date_optional"),("Date effectuée","done_date","date_optional"),
            ("Coût FCFA","cost","float"),("Notes","notes","text")
        ], ["id","subject","species","treatment","category","due_date","done_date","cost","notes"])
        self.build_data_tab("Aliments / stocks", "feed", [
            ("Aliment","name","text"),("Catégorie","category","text"),
            ("Quantité en stock","quantity","float"),("Unité (kg/sac)","unit","text"),
            ("Seuil alerte","min_stock","float"),("Prix unitaire FCFA","unit_price","float"),
            ("Date achat","purchase_date","date"),("Fournisseur","supplier","text")
        ], ["id","name","category","quantity","unit","min_stock","unit_price","purchase_date","supplier"])
        self.build_data_tab("Utilisation aliments", "feed_usage", [
            ("ID aliment","feed_id","int"),("Quantité utilisée","quantity","float"),
            ("Date utilisation","use_date","date"),("Lot/animal","subject","text")
        ], ["id","feed_id","quantity","use_date","subject"])
        self.build_data_tab("Production", "production", [
            ("Produit (œufs/lait...)","product","text"),("Espèce","species","text"),
            ("Quantité","quantity","float"),("Unité","unit","text"),
            ("Date production","production_date","date"),("Notes","notes","text")
        ], ["id","product","species","quantity","unit","production_date","notes"])
        self.build_data_tab("Ventes", "sales", [
            ("Produit vendu","product","text"),("Quantité","quantity","float"),
            ("Prix unitaire FCFA","unit_price","float"),("Date vente","sale_date","date"),
            ("Client","customer","text")
        ], ["id","product","quantity","unit_price","sale_date","customer"])
        self.build_data_tab("Dépenses", "expenses", [
            ("Catégorie","category","text"),("Description","description","text"),
            ("Montant FCFA","amount","float"),("Date","expense_date","date"),
            ("Fournisseur","supplier","text")
        ], ["id","category","description","amount","expense_date","supplier"])
        self.build_mortality_tab()
        self.build_alerts_tab()
        self.build_tools_tab()
        self.refresh_dashboard()

    def build_dashboard(self):
        self.dashboard = ttk.Frame(self.tabs, padding=15)
        self.tabs.add(self.dashboard, text="Tableau de bord")
        ttk.Label(self.dashboard, text="SYNTHÈSE DE L'EXPLOITATION",
                  font=("Arial", 18, "bold")).pack(anchor="w", pady=8)
        self.stats = ttk.Treeview(self.dashboard, columns=("ind","val"), show="headings", height=12)
        self.stats.heading("ind", text="Indicateur")
        self.stats.heading("val", text="Valeur")
        self.stats.column("ind", width=380)
        self.stats.column("val", width=250)
        self.stats.pack(fill="both", expand=True)

    def refresh_dashboard(self):
        if not hasattr(self, "stats"):
            return
        for item in self.stats.get_children():
            self.stats.delete(item)
        for k,v in db.dashboard().items():
            value = f"{v:,.0f} FCFA" if "FCFA" in k else str(v)
            self.stats.insert("", "end", values=(k,value))

    def build_data_tab(self, title, table, fields, columns):
        frame = ttk.Frame(self.tabs, padding=10)
        self.tabs.add(frame, text=title)
        form = ttk.LabelFrame(frame, text="Nouvel enregistrement", padding=8)
        form.pack(fill="x", pady=5)
        entries = {}
        for i,(label,key,kind) in enumerate(fields):
            r, c = divmod(i, 3)
            c *= 2
            ttk.Label(form,text=label).grid(row=r,column=c,padx=4,pady=4,sticky="w")
            e = ttk.Entry(form,width=20)
            e.grid(row=r,column=c+1,padx=4,pady=4)
            if kind == "date":
                e.insert(0,date.today().isoformat())
            entries[key] = (e,kind)
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=12)
        for col in columns:
            tree.heading(col,text=col.replace("_"," ").title())
            tree.column(col,width=115,anchor="center")
        tree.pack(fill="both",expand=True,pady=8)
        buttons = ttk.Frame(frame)
        buttons.pack(fill="x")
        ttk.Button(buttons,text="Enregistrer",
                   command=lambda:self.insert_record(table,fields,entries,tree)).pack(side="left",padx=4)
        ttk.Button(buttons,text="Supprimer sélection",
                   command=lambda:self.delete_record(table,tree)).pack(side="left",padx=4)
        ttk.Button(buttons,text="Actualiser",
                   command=lambda:self.refresh_tree(table,columns,tree)).pack(side="left",padx=4)
        self.refresh_tree(table,columns,tree)

    def insert_record(self, table, fields, entries, tree):
        vals, cols = [], []
        try:
            for label,key,kind in fields:
                raw = entries[key][0].get().strip()
                if not raw and kind in ("date_optional","int_optional"):
                    value = None if kind == "int_optional" else ""
                elif not raw:
                    raise ValueError(f"Champ obligatoire : {label}")
                elif kind in ("int","int_optional"):
                    value = int(raw)
                    if kind == "int" and value <= 0: raise ValueError("La quantité doit être positive.")
                elif kind == "float":
                    value = float(raw.replace(",","."))
                    if value < 0: raise ValueError("Montant négatif interdit.")
                elif kind in ("date","date_optional"):
                    if raw:
                        date.fromisoformat(raw)
                    value = raw
                else:
                    value = raw
                cols.append(key); vals.append(value)
            placeholders = ",".join("?" for _ in vals)
            db.execute(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders})", vals)
            for e,kind in entries.values():
                e.delete(0,tk.END)
                if kind == "date": e.insert(0,date.today().isoformat())
            self.refresh_tree(table, [c for c in tree["columns"]], tree)
            self.refresh_dashboard()
            messagebox.showinfo("DRIGO","Enregistrement effectué.")
        except (ValueError, Exception) as exc:
            messagebox.showerror("Saisie",str(exc))

    def refresh_tree(self, table, columns, tree):
        for item in tree.get_children():
            tree.delete(item)
        safe_cols = ",".join(columns)
        try:
            rows = db.all(f"SELECT {safe_cols} FROM {table} ORDER BY id DESC LIMIT 500")
            for row in rows:
                tree.insert("", "end", values=[row[c] for c in columns])
        except Exception:
            pass

    def delete_record(self, table, tree):
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("DRIGO","Sélectionnez une ligne.")
            return
        if messagebox.askyesno("Confirmation","Supprimer l'enregistrement sélectionné ?"):
            ident = tree.item(selected[0])["values"][0]
            db.execute(f"DELETE FROM {table} WHERE id=?",(ident,))
            self.refresh_tree(table,list(tree["columns"]),tree)
            self.refresh_dashboard()

    def build_mortality_tab(self):
        frame = ttk.Frame(self.tabs,padding=15)
        self.tabs.add(frame,text="Mortalités")
        ttk.Label(frame,text="Enregistrer une mortalité",font=("Arial",16,"bold")).pack(pady=8)
        fields = [("ID lot","lot_id"),("ID animal (facultatif)","animal_id"),
                  ("Quantité","quantity"),("Date","event_date"),("Motif","reason")]
        entries={}
        for label,key in fields:
            ttk.Label(frame,text=label).pack()
            e=ttk.Entry(frame,width=35); e.pack(pady=3)
            if key=="event_date": e.insert(0,date.today().isoformat())
            if key in ("lot_id","animal_id"): e.insert(0,"")
            entries[key]=e
        def save():
            try:
                lot=entries["lot_id"].get().strip()
                animal=entries["animal_id"].get().strip()
                q=int(entries["quantity"].get())
                d=entries["event_date"].get().strip()
                date.fromisoformat(d)
                if q<=0: raise ValueError("Quantité invalide.")
                if bool(lot)==bool(animal): raise ValueError("Indiquer soit un ID de lot, soit un ID animal.")
                if lot:
                    r=db.one("SELECT initial_count FROM lots WHERE id=?",(int(lot),))
                    if not r: raise ValueError("Lot introuvable.")
                    used=db.one("SELECT COALESCE(SUM(quantity),0) n FROM mortalities WHERE lot_id=?",(int(lot),))["n"]
                    if q > r["initial_count"]-used: raise ValueError("Effectif du lot insuffisant.")
                    db.execute("INSERT INTO mortalities(lot_id,quantity,event_date,reason) VALUES(?,?,?,?)",
                               (int(lot),q,d,entries["reason"].get()))
                else:
                    db.execute("INSERT INTO mortalities(animal_id,quantity,event_date,reason) VALUES(?,?,?,?)",
                               (int(animal),q,d,entries["reason"].get()))
                self.refresh_dashboard()
                messagebox.showinfo("DRIGOi","Mortalité enregistrée.")
            except Exception as exc: messagebox.showerror("Erreur",str(exc))
        ttk.Button(frame,text="ENREGISTRER",command=save).pack(pady=12)

    def build_alerts_tab(self):
        frame=ttk.Frame(self.tabs,padding=12); self.tabs.add(frame,text="Alertes")
        ttk.Label(frame,text="ALERTES ET RAPPELS",font=("Arial",16,"bold")).pack(anchor="w",pady=8)
        box=tk.Text(frame,height=22,wrap="word",font=("Arial",11))
        box.pack(fill="both",expand=True)
        def refresh():
            box.delete("1.0","end")
            low,due=db.alerts()
            box.insert("end","STOCKS À RÉAPPROVISIONNER\n")
            box.insert("end","-"*45+"\n")
            if not low: box.insert("end","Aucun stock sous le seuil.\n")
            for r in low:
                box.insert("end",f"• {r['name']} : {r['quantity']} {r['unit']} (seuil {r['min_stock']})\n")
            box.insert("end","\nVACCINATIONS / SOINS À VENIR OU EN RETARD\n")
            box.insert("end","-"*45+"\n")
            if not due: box.insert("end","Aucun rappel dans les 7 prochains jours.\n")
            for r in due:
                box.insert("end",f"• {r['subject']} — {r['treatment']} : {r['due_date']}\n")
        ttk.Button(frame,text="Actualiser les alertes",command=refresh).pack(anchor="w",pady=6)
        refresh()

    def build_tools_tab(self):
        frame=ttk.Frame(self.tabs,padding=20); self.tabs.add(frame,text="Rapports / Comptes")
        ttk.Label(frame,text="OUTILS DE GESTION",font=("Arial",17,"bold")).pack(anchor="w",pady=10)
        ttk.Button(frame,text="Exporter le rapport PDF",
                   command=self.pdf).pack(anchor="w",pady=8)
        ttk.Button(frame,text="Afficher graphique financier",
                   command=lambda: show_rapports_design(self)).pack(anchor="w",pady=8)
        ttk.Button(frame,text="Changer mon mot de passe",
                   command=self.change_password).pack(anchor="w",pady=8)
        if self.user["role"]=="Administrateur":
            ttk.Button(frame,text="Créer un compte employé",
                       command=self.create_user).pack(anchor="w",pady=8)
        ttk.Label(frame,text="Devise : FCFA | Base de données locale SQLite").pack(anchor="w",pady=18)

    def pdf(self):
        path=filedialog.asksaveasfilename(defaultextension=".pdf",
                    filetypes=[("PDF","*.pdf")],initialfile="rapport_drigo.pdf")
        if path:
            try:
                export_pdf(db,path)
                messagebox.showinfo("PDF",f"Rapport créé :\n{path}")
            except Exception as exc: messagebox.showerror("PDF",str(exc))

    def chart(self):
        try:
            import matplotlib.pyplot as plt
            sales=db.one("SELECT COALESCE(SUM(quantity*unit_price),0) n FROM sales")["n"]
            expenses=db.one("SELECT COALESCE(SUM(amount),0) n FROM expenses")["n"]
            feed=db.one("SELECT COALESCE(SUM(quantity*unit_price),0) n FROM feed")["n"]
            health=db.one("SELECT COALESCE(SUM(cost),0) n FROM health")["n"]
            labels=["Ventes","Dépenses","Aliments","Santé"]
            values=[sales,expenses,feed,health]
            plt.figure(figsize=(8,4))
            plt.bar(labels,values)
            plt.title("FASO WÈRÈ — Synthèse financière (FCFA)")
            plt.ylabel("FCFA")
            plt.tight_layout()
            plt.show()
        except Exception as exc:
            messagebox.showerror("Graphique",str(exc))

    def change_password(self):
        win=tk.Toplevel(self.root); win.title("Changer le mot de passe")
        ttk.Label(win,text="Nouveau mot de passe").pack(padx=15,pady=8)
        e=tk.Entry(win,show="*"); e.pack(padx=15)
        def save():
            if len(e.get())<10:
                messagebox.showwarning("Sécurité","Utilisez au moins 10 caractères.")
                return
            db.change_password(self.user["id"],e.get())
            messagebox.showinfo("Sécurité","Mot de passe modifié.")
            win.destroy()
        ttk.Button(win,text="Enregistrer",command=save).pack(pady=12)

    def create_user(self):
        win=tk.Toplevel(self.root); win.title("Créer un utilisateur")
        labels=["Identifiant","Mot de passe","Rôle (Employé ou Administrateur)"]
        es=[]
        for lab in labels:
            ttk.Label(win,text=lab).pack(padx=12,pady=4)
            e=tk.Entry(win,show="*" if lab=="Mot de passe" else "")
            e.pack(padx=12); es.append(e)
        def save():
            try:
                if len(es[0].get().strip())<3 or len(es[1].get())<10:
                    raise ValueError("Identifiant : 3 caractères minimum ; mot de passe : 10 minimum.")
                role=es[2].get().strip()
                if role not in ("Employé","Administrateur"):
                    raise ValueError("Rôle : Employé ou Administrateur.")
                db.add_user(es[0].get().strip(),es[1].get(),role)
                messagebox.showinfo("Compte","Utilisateur créé.")
                win.destroy()
            except Exception as exc: messagebox.showerror("Compte",str(exc))
        ttk.Button(win,text="Créer",command=save).pack(pady=12)

if __name__ == "__main__":
    root=tk.Tk()
    app=DrigoApp(root)
    def close():
        pass
        root.destroy()
    root.protocol("WM_DELETE_WINDOW",close)
    root.mainloop()
