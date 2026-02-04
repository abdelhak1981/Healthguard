import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
from datetime import datetime

class HealthGuardGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🏥 HealthGuard - Krankheitsinformationssystem")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2C3E50')
        
        # Initialisiere status_label zuerst
        self.status_label = None
        
        # Stelle sicher, dass das Datenverzeichnis existiert
        os.makedirs('data', exist_ok=True)
        
        # Style konfigurieren
        self.setup_styles()
        
        # Daten laden
        self.diseases = self.load_diseases()
        self.categories = self.load_categories()
        self.user_profile = self.load_user_profile()
        
        # Haupt-UI erstellen
        self.create_main_ui()
        self.create_modern_menu()
        
    def setup_styles(self):
        """Konfiguriert die Styles für die App"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Farbpalette
        self.colors = {
            'primary': '#3498DB',
            'secondary': '#2ECC71',
            'accent': '#E74C3C',
            'warning': '#F39C12',
            'background': '#2C3E50',
            'card_bg': '#34495E',
            'text_light': '#ECF0F1',
            'text_dark': '#2C3E50'
        }
        
        # Style konfigurieren
        self.style.configure('TFrame', background=self.colors['background'])
        self.style.configure('Title.TLabel', 
                           background=self.colors['background'],
                           foreground=self.colors['text_light'],
                           font=('Arial', 16, 'bold'))
        
        self.style.configure('Card.TFrame', 
                           background=self.colors['card_bg'],
                           relief='raised',
                           borderwidth=2)
        
        self.style.configure('Primary.TButton',
                           background=self.colors['primary'],
                           foreground='white',
                           font=('Arial', 10, 'bold'))
        
        self.style.configure('Accent.TButton',
                           background=self.colors['accent'],
                           foreground='white',
                           font=('Arial', 10, 'bold'))

    def create_main_ui(self):
        """Erstellt die Hauptbenutzeroberfläche"""
        # Hauptcontainer
        main_container = ttk.Frame(self.root)
        main_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Header
        self.create_header(main_container)
        
        # Hauptbereich mit Navigation und Content
        main_content = ttk.Frame(main_container)
        main_content.pack(fill='both', expand=True, pady=10)
        
        # Linke Navigation
        self.create_navigation(main_content)
        
        # Rechter Content-Bereich
        self.create_content_area(main_content)
        
        # Statusleiste (JETZT am Ende, nachdem alles andere erstellt wurde)
        self.create_status_bar(main_container)

    def create_header(self, parent):
        """Erstellt den Header-Bereich"""
        header_frame = ttk.Frame(parent, style='Card.TFrame')
        header_frame.pack(fill='x', pady=(0, 10))
        
        # Titel
        title_label = ttk.Label(header_frame, 
                              text="🏥 HealthGuard - Ihr Gesundheitsassistent",
                              style='Title.TLabel',
                              font=('Arial', 20, 'bold'))
        title_label.pack(side='left', padx=20, pady=15)
        
        # Datum und Zeit
        self.time_label = ttk.Label(header_frame, 
                                  text=self.get_current_time(),
                                  background=self.colors['card_bg'],
                                  foreground=self.colors['text_light'])
        self.time_label.pack(side='right', padx=20, pady=15)
        
        # Zeit aktualisieren
        self.update_time()

    def create_navigation(self, parent):
        """Erstellt die Navigationsleiste"""
        nav_frame = ttk.Frame(parent, width=250, style='Card.TFrame')
        nav_frame.pack(side='left', fill='y', padx=(0, 10))
        nav_frame.pack_propagate(False)
        
        # Navigations-Buttons
        nav_buttons = [
            ("📊 Dashboard", self.show_dashboard),
            ("📋 Krankheiten", self.show_disease_browser),
            ("🔍 Symptom-Checker", self.show_symptom_checker),
            ("🚨 Notfall-Guide", self.show_emergency_guide),
            ("💊 Medikamente", self.show_medication_tracker),
            ("👤 Mein Profil", self.show_user_profile),
            ("⚙️ Einstellungen", self.show_settings)
        ]
        
        for text, command in nav_buttons:
            btn = ttk.Button(nav_frame, 
                           text=text,
                           command=command,
                           style='Primary.TButton',
                           width=20)
            btn.pack(padx=20, pady=8, fill='x')

    def create_content_area(self, parent):
        """Erstellt den Haupt-Content-Bereich"""
        self.content_frame = ttk.Frame(parent, style='Card.TFrame')
        self.content_frame.pack(side='left', fill='both', expand=True)
        
        # Standard-Content (Dashboard)
        self.show_dashboard()

    def create_status_bar(self, parent):
        """Erstellt die Statusleiste"""
        status_frame = ttk.Frame(parent, style='Card.TFrame')
        status_frame.pack(fill='x', pady=(10, 0))
        
        # Status-Label erstellen und dem self-Objekt zuweisen
        self.status_label = ttk.Label(status_frame,
                                    text="Bereit - HealthGuard App gestartet",
                                    background=self.colors['card_bg'],
                                    foreground=self.colors['text_light'])
        self.status_label.pack(side='left', padx=20, pady=8)

    def create_modern_menu(self):
        """Erstellt ein modernes Menü"""
        menubar = tk.Menu(self.root)
        
        # Datei-Menü
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="Daten exportieren", command=self.export_data)
        file_menu.add_separator()
        file_menu.add_command(label="Beenden", command=self.root.quit)
        menubar.add_cascade(label="Datei", menu=file_menu)
        
        # Ansicht-Menü
        view_menu = tk.Menu(menubar, tearoff=0)
        view_menu.add_command(label="Dashboard", command=self.show_dashboard)
        view_menu.add_command(label="Zurücksetzen", command=self.show_dashboard)
        menubar.add_cascade(label="Ansicht", menu=view_menu)
        
        # Hilfe-Menü
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Über HealthGuard", command=self.show_about_dialog)
        help_menu.add_command(label="Hilfe", command=self.show_help)
        menubar.add_cascade(label="Hilfe", menu=help_menu)
        
        self.root.config(menu=menubar)

    def show_dashboard(self):
        """Zeigt das Dashboard"""
        self.clear_content()
        self.update_status("Dashboard - Übersicht über Ihre Gesundheit")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Willkommensnachricht
        welcome_frame = ttk.Frame(main_frame, style='Card.TFrame')
        welcome_frame.pack(fill='x', pady=(0, 20))
        
        welcome_text = "🌟 Willkommen bei HealthGuard! 🌟\nIhr persönlicher Gesundheitsassistent"
        ttk.Label(welcome_frame,
                 text=welcome_text,
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 16, 'bold')).pack(padx=20, pady=15)
        
        # Statistiken oben
        stats_frame = ttk.Frame(main_frame, style='Card.TFrame')
        stats_frame.pack(fill='x', pady=(0, 20))
        
        stats_data = [
            ("📋 Krankheiten", len(self.diseases.get('diseases', []))),
            ("📂 Kategorien", len(self.categories.get('categories', []))),
            ("💊 Meine Medikamente", len(self.user_profile.get('medications', []))),
            ("👤 Profil", "Vollständig" if self.user_profile.get('personal_info', {}).get('name') else "Unvollständig")
        ]
        
        for i, (text, value) in enumerate(stats_data):
            stat_frame = ttk.Frame(stats_frame, style='Card.TFrame')
            stat_frame.pack(side='left', fill='both', expand=True, padx=10, pady=10)
            
            ttk.Label(stat_frame, text=text,
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 11)).pack(pady=5)
            
            ttk.Label(stat_frame, text=str(value),
                     background=self.colors['card_bg'],
                     foreground=self.colors['primary'],
                     font=('Arial', 16, 'bold')).pack(pady=5)
        
        # Schnellzugriffe
        quick_access_frame = ttk.Frame(main_frame, style='Card.TFrame')
        quick_access_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(quick_access_frame,
                 text="⚡ Schnellzugriff",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 14, 'bold')).pack(padx=20, pady=10)
        
        quick_buttons = [
            ("🔍 Symptom-Checker starten", self.show_symptom_checker),
            ("🚨 Notfall-Guide öffnen", self.show_emergency_guide),
            ("💊 Medikamente verwalten", self.show_medication_tracker),
            ("📋 Krankheiten durchsuchen", self.show_disease_browser)
        ]
        
        for text, command in quick_buttons:
            btn = ttk.Button(quick_access_frame,
                            text=text,
                            command=command,
                            style='Primary.TButton')
            btn.pack(fill='x', padx=20, pady=5)
        
        # Beliebte Krankheiten
        self.create_popular_diseases(main_frame)

    def create_popular_diseases(self, parent):
        """Zeigt beliebte Krankheiten"""
        recent_frame = ttk.Frame(parent, style='Card.TFrame')
        recent_frame.pack(fill='both', expand=True)
        
        ttk.Label(recent_frame,
                 text="📚 Beliebte Krankheiten",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 14, 'bold')).pack(padx=20, pady=10)
        
        # Zeige erste 5 Krankheiten als Beispiel
        diseases = self.diseases.get('diseases', [])[:5]
        
        for disease in diseases:
            disease_frame = ttk.Frame(recent_frame, style='Card.TFrame')
            disease_frame.pack(fill='x', padx=20, pady=5)
            
            ttk.Label(disease_frame,
                     text=disease['name'],
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 11, 'bold')).pack(side='left', padx=10, pady=5)
            
            ttk.Button(disease_frame,
                      text="Details →",
                      command=lambda d=disease: self.show_disease_details_popup(d),
                      style='Primary.TButton').pack(side='right', padx=10, pady=5)

    def show_disease_browser(self):
        """Zeigt den Krankheiten-Browser"""
        self.clear_content()
        self.update_status("Krankheiten-Browser - Durchsuchen Sie unsere Krankheitsdatenbank")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Suchleiste oben
        search_frame = ttk.Frame(main_frame, style='Card.TFrame')
        search_frame.pack(fill='x', pady=(0, 10))
        
        ttk.Label(search_frame, 
                 text="Krankheit suchen:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).pack(side='left', padx=10, pady=10)
        
        self.search_var = tk.StringVar()
        search_entry = ttk.Entry(search_frame, 
                               textvariable=self.search_var,
                               width=40,
                               font=('Arial', 10))
        search_entry.pack(side='left', padx=10, pady=10)
        search_entry.bind('<KeyRelease>', self.search_diseases)
        
        ttk.Button(search_frame,
                  text="🔍 Suchen",
                  command=self.perform_search,
                  style='Primary.TButton').pack(side='left', padx=10, pady=10)
        
        # Kategorie-Filter
        ttk.Button(search_frame,
                  text="📂 Nach Kategorie",
                  command=self.show_categories,
                  style='Primary.TButton').pack(side='left', padx=10, pady=10)
        
        # Hauptbereich mit Listbox und Details
        content_container = ttk.Frame(main_frame)
        content_container.pack(fill='both', expand=True)
        
        # Linke Seite - Krankheitsliste
        list_frame = ttk.Frame(content_container, style='Card.TFrame')
        list_frame.pack(side='left', fill='y', padx=(0, 10))
        
        ttk.Label(list_frame,
                 text="Krankheiten:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 12, 'bold')).pack(padx=10, pady=10)
        
        # Listbox mit Scrollbar
        list_container = ttk.Frame(list_frame)
        list_container.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.disease_listbox = tk.Listbox(list_container,
                                        bg=self.colors['card_bg'],
                                        fg=self.colors['text_light'],
                                        font=('Arial', 10),
                                        selectbackground=self.colors['primary'],
                                        relief='flat',
                                        height=20)
        
        scrollbar = ttk.Scrollbar(list_container, orient='vertical')
        self.disease_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.disease_listbox.yview)
        
        self.disease_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.disease_listbox.bind('<<ListboxSelect>>', self.on_disease_select)
        
        # Rechte Seite - Details
        self.detail_frame = ttk.Frame(content_container, style='Card.TFrame')
        self.detail_frame.pack(side='left', fill='both', expand=True)
        
        # Fülle die Liste
        self.populate_disease_list()

    def populate_disease_list(self, diseases=None):
        """Füllt die Krankheiten-Liste"""
        self.disease_listbox.delete(0, tk.END)
        
        if diseases is None:
            diseases = self.diseases.get('diseases', [])
        
        self.current_disease_list = diseases
        
        for disease in diseases:
            self.disease_listbox.insert(tk.END, disease['name'])

    def search_diseases(self, event=None):
        """Suchfunktion für Krankheiten"""
        search_term = self.search_var.get().lower()
        if not search_term:
            self.populate_disease_list()
            return
        
        filtered_diseases = []
        for disease in self.diseases.get('diseases', []):
            if search_term in disease['name'].lower():
                filtered_diseases.append(disease)
        
        self.populate_disease_list(filtered_diseases)

    def perform_search(self):
        """Führt die Suche aus"""
        self.search_diseases()

    def show_categories(self):
        """Zeigt Kategorie-Auswahl"""
        categories = self.categories.get('categories', [])
        
        # Erstelle neues Fenster für Kategorieauswahl
        category_window = tk.Toplevel(self.root)
        category_window.title("Kategorien auswählen")
        category_window.geometry("400x500")
        category_window.configure(bg=self.colors['background'])
        
        ttk.Label(category_window,
                 text="Wählen Sie eine Kategorie:",
                 background=self.colors['background'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 14, 'bold')).pack(padx=20, pady=20)
        
        for category in categories:
            btn = ttk.Button(category_window,
                           text=f"{category.get('icon', '📂')} {category['name']}",
                           command=lambda c=category: self.filter_by_category(c, category_window),
                           style='Primary.TButton',
                           width=30)
            btn.pack(padx=20, pady=5)

    def filter_by_category(self, category, window):
        """Filtert Krankheiten nach Kategorie"""
        window.destroy()
        filtered_diseases = []
        for disease in self.diseases.get('diseases', []):
            if disease.get('category') == category['name']:
                filtered_diseases.append(disease)
        
        self.populate_disease_list(filtered_diseases)
        self.update_status(f"Gezeigt: {len(filtered_diseases)} Krankheiten in {category['name']}")

    def on_disease_select(self, event):
        """Wird aufgerufen wenn eine Krankheit ausgewählt wird"""
        selection = self.disease_listbox.curselection()
        if not selection:
            return
        
        disease_index = selection[0]
        disease = self.current_disease_list[disease_index]
        self.show_disease_details(disease)

    def show_disease_details(self, disease):
        """Zeigt detaillierte Informationen über eine Krankheit"""
        # Lösche vorherige Details
        for widget in self.detail_frame.winfo_children():
            widget.destroy()
        
        # Erstelle Notebook für Tabs
        notebook = ttk.Notebook(self.detail_frame)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Tab 1: Übersicht
        overview_frame = ttk.Frame(notebook, style='Card.TFrame')
        notebook.add(overview_frame, text='📋 Übersicht')
        
        self.create_overview_tab(overview_frame, disease)
        
        # Tab 2: Symptome
        symptoms_frame = ttk.Frame(notebook, style='Card.TFrame')
        notebook.add(symptoms_frame, text='🩺 Symptome')
        
        self.create_symptoms_tab(symptoms_frame, disease)
        
        # Tab 3: Behandlung
        treatment_frame = ttk.Frame(notebook, style='Card.TFrame')
        notebook.add(treatment_frame, text='💊 Behandlung')
        
        self.create_treatment_tab(treatment_frame, disease)
        
        # Tab 4: Prävention
        prevention_frame = ttk.Frame(notebook, style='Card.TFrame')
        notebook.add(prevention_frame, text='🛡️ Prävention')
        
        self.create_prevention_tab(prevention_frame, disease)

    def create_overview_tab(self, parent, disease):
        """Erstellt den Übersicht-Tab"""
        text_widget = scrolledtext.ScrolledText(parent,
                                              wrap=tk.WORD,
                                              width=60,
                                              height=20,
                                              font=('Arial', 11),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'],
                                              relief='flat')
        
        content = f"""
{disease['name']}

📖 ÜBERBLICK:
{disease.get('overview', 'Keine Informationen verfügbar.')}

📂 KATEGORIE:
{disease.get('category', 'Nicht kategorisiert')}

🔬 URSACHEN:
{chr(10).join(f"• {cause}" for cause in disease.get('causes', ['Keine Informationen verfügbar']))}
        """
        
        text_widget.insert('1.0', content)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True, padx=10, pady=10)

    def create_symptoms_tab(self, parent, disease):
        """Erstellt den Symptome-Tab"""
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Häufige Symptome
        ttk.Label(main_frame,
                 text="Häufige Symptome:",
                 font=('Arial', 12, 'bold'),
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).pack(anchor='w', pady=(0, 10))
        
        symptoms_frame = ttk.Frame(main_frame, style='Card.TFrame')
        symptoms_frame.pack(fill='x', pady=(0, 20))
        
        common_symptoms = disease.get('symptoms', {}).get('common', [])
        for symptom in common_symptoms:
            symptom_text = f"• {symptom['symptom']} (Schwere: {symptom['severity']})"
            ttk.Label(symptoms_frame,
                     text=symptom_text,
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 10)).pack(anchor='w', padx=10, pady=2)
        
        # Notfallsymptome
        emergency_symptoms = disease.get('symptoms', {}).get('emergency', [])
        if emergency_symptoms:
            ttk.Label(main_frame,
                     text="🚨 Notfallsymptome:",
                     font=('Arial', 12, 'bold'),
                     background=self.colors['card_bg'],
                     foreground=self.colors['accent']).pack(anchor='w', pady=(0, 10))
            
            emergency_frame = ttk.Frame(main_frame, style='Card.TFrame')
            emergency_frame.pack(fill='x')
            
            for symptom in emergency_symptoms:
                ttk.Label(emergency_frame,
                         text=f"• {symptom}",
                         background=self.colors['card_bg'],
                         foreground=self.colors['accent'],
                         font=('Arial', 10, 'bold')).pack(anchor='w', padx=10, pady=2)

    def create_treatment_tab(self, parent, disease):
        """Erstellt den Behandlung-Tab"""
        text_widget = scrolledtext.ScrolledText(parent,
                                              wrap=tk.WORD,
                                              width=60,
                                              height=20,
                                              font=('Arial', 11),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'],
                                              relief='flat')
        
        medications = disease.get('treatment', {}).get('medications', [])
        lifestyle = disease.get('treatment', {}).get('lifestyle', [])
        
        content = "💊 MEDIKAMENTE:\n\n"
        if medications:
            for med in medications:
                content += f"• {med['name']} ({med['type']})\n"
                content += f"  Zweck: {med['purpose']}\n\n"
        else:
            content += "Keine Medikamenteninformationen verfügbar.\n\n"
        
        content += "🏃 LEBENSSTIL & MANAGEMENT:\n\n"
        if lifestyle:
            for item in lifestyle:
                content += f"• {item}\n"
        else:
            content += "Keine Lebensstil-Empfehlungen verfügbar."
        
        text_widget.insert('1.0', content)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True, padx=10, pady=10)

    def create_prevention_tab(self, parent, disease):
        """Erstellt den Prävention-Tab"""
        text_widget = scrolledtext.ScrolledText(parent,
                                              wrap=tk.WORD,
                                              width=60,
                                              height=20,
                                              font=('Arial', 11),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'],
                                              relief='flat')
        
        prevention = disease.get('prevention', [])
        
        content = "🛡️ PRÄVENTIONSMASSNAHMEN:\n\n"
        if prevention:
            for item in prevention:
                content += f"• {item}\n"
        else:
            content += "Keine spezifischen Präventionsmaßnahmen verfügbar."
        
        text_widget.insert('1.0', content)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True, padx=10, pady=10)

    def show_disease_details_popup(self, disease):
        """Zeigt Krankheitsdetails in einem Popup-Fenster"""
        popup = tk.Toplevel(self.root)
        popup.title(f"Krankheitsdetails - {disease['name']}")
        popup.geometry("700x800")
        popup.configure(bg=self.colors['background'])
        
        notebook = ttk.Notebook(popup)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Übersicht Tab
        overview_frame = ttk.Frame(notebook)
        notebook.add(overview_frame, text='📋 Übersicht')
        
        overview_text = scrolledtext.ScrolledText(overview_frame, 
                                                wrap=tk.WORD, 
                                                font=('Arial', 11),
                                                bg=self.colors['card_bg'],
                                                fg=self.colors['text_light'])
        overview_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        content = f"""{disease['name']}

Überblick:
{disease.get('overview', 'N/A')}

Kategorie: {disease.get('category', 'N/A')}
"""
        overview_text.insert('1.0', content)
        overview_text.config(state='disabled')

    def show_symptom_checker(self):
        """Zeigt den Symptom-Checker"""
        self.clear_content()
        self.update_status("Symptom-Checker - Analysieren Sie Ihre Symptome")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Eingabebereich
        input_frame = ttk.Frame(main_frame, style='Card.TFrame')
        input_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(input_frame,
                 text="Geben Sie Ihre Symptome ein (durch Komma getrennt):",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 12, 'bold')).pack(padx=20, pady=10)
        
        self.symptoms_entry = scrolledtext.ScrolledText(input_frame,
                                                      height=4,
                                                      font=('Arial', 11),
                                                      wrap=tk.WORD)
        self.symptoms_entry.pack(fill='x', padx=20, pady=(0, 10))
        
        ttk.Button(input_frame,
                  text="🔍 Symptome analysieren",
                  command=self.analyze_symptoms,
                  style='Primary.TButton').pack(padx=20, pady=10)
        
        # Ergebnisse Bereich
        self.results_frame = ttk.Frame(main_frame, style='Card.TFrame')
        self.results_frame.pack(fill='both', expand=True)

    def analyze_symptoms(self):
        """Analysiert die eingegebenen Symptome"""
        symptoms_text = self.symptoms_entry.get('1.0', tk.END).strip()
        if not symptoms_text:
            messagebox.showwarning("Eingabe fehlt", "Bitte geben Sie Symptome ein.")
            return
        
        symptoms = [s.strip() for s in symptoms_text.split(',') if s.strip()]
        
        # Lösche vorherige Ergebnisse
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        # Führe Analyse durch
        possible_conditions = []
        user_symptoms = [s.lower() for s in symptoms]
        
        for disease in self.diseases.get('diseases', []):
            disease_symptoms = [
                s['symptom'].lower() for s in disease.get('symptoms', {}).get('common', [])
            ]
            
            matches = sum(1 for user_sym in user_symptoms 
                         if any(user_sym in dis_sym for dis_sym in disease_symptoms))
            
            if matches > 0:
                possible_conditions.append({
                    'disease': disease,
                    'matches': matches
                })
        
        # Zeige Ergebnisse
        if possible_conditions:
            ttk.Label(self.results_frame,
                     text="🤔 Mögliche Erkrankungen:",
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 14, 'bold')).pack(padx=20, pady=10)
            
            # Sortiere nach Übereinstimmungen
            possible_conditions.sort(key=lambda x: x['matches'], reverse=True)
            
            for i, condition in enumerate(possible_conditions[:5], 1):
                disease = condition['disease']
                
                condition_frame = ttk.Frame(self.results_frame, style='Card.TFrame')
                condition_frame.pack(fill='x', padx=20, pady=5)
                
                ttk.Label(condition_frame,
                         text=f"{i}. {disease['name']} ({condition['matches']} Übereinstimmungen)",
                         background=self.colors['card_bg'],
                         foreground=self.colors['text_light'],
                         font=('Arial', 11, 'bold')).pack(anchor='w', padx=10, pady=5)
                
                ttk.Button(condition_frame,
                          text="Details anzeigen",
                          command=lambda d=disease: self.show_disease_details_popup(d),
                          style='Primary.TButton').pack(anchor='w', padx=10, pady=(0, 5))
        else:
            ttk.Label(self.results_frame,
                     text="❌ Keine passenden Erkrankungen gefunden.",
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 12)).pack(padx=20, pady=20)
            
            ttk.Label(self.results_frame,
                     text="💡 Tipp: Konsultieren Sie einen Arzt für eine genaue Diagnose.",
                     background=self.colors['card_bg'],
                     foreground=self.colors['text_light'],
                     font=('Arial', 10)).pack(padx=20, pady=10)

    def show_emergency_guide(self):
        """Zeigt den Notfall-Guide"""
        self.clear_content()
        self.update_status("Notfall-Guide - Wichtige Informationen für Notfälle")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        text_widget = scrolledtext.ScrolledText(main_frame,
                                              wrap=tk.WORD,
                                              font=('Arial', 12),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'])
        
        emergency_info = """
🚨 NOTFALL-GUIDE 🚨

WICHTIG: Bei lebensbedrohlichen Notfällen sofort 112 anrufen!

🔴 NOTFALLSYMPTOME - SOFORT 112 RUFEN BEI:

• Atemnot oder schwere Atembeschwerden
• Starke Brustschmerzen oder Druckgefühl
• Plötzliche Lähmungen oder Sprachschwierigkeiten
• Bewusstlosigkeit oder starke Benommenheit
• Starke, unkontrollierbare Blutungen
• Schwere Verbrennungen

🟡 WICHTIGE NOTFALLKONTAKTE:

• Rettungsdienst: 112
• Giftnotruf: 030-19240
• Ärztlicher Bereitschaftsdienst: 116117

🟢 ERSTE HILFE - GRUNDLEGENDE MASSNAHMEN:

1. Bewusstlosigkeit:
   - Atmung prüfen
   - Stabile Seitenlage
   - Notarzt rufen

2. Starke Blutung:
   - Druckverband anlegen
   - Wunde hochlagern
   - Notarzt rufen

⚠️ HINWEIS: Dieser Guide ersetzt keinen Erste-Hilfe-Kurs!
        """
        
        text_widget.insert('1.0', emergency_info)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True)

    def show_medication_tracker(self):
        """Zeigt den Medikamenten-Tracker"""
        self.clear_content()
        self.update_status("Medikamenten-Tracker - Verwalten Sie Ihre Medikamente")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Eingabe-Formular
        form_frame = ttk.Frame(main_frame, style='Card.TFrame')
        form_frame.pack(fill='x', pady=(0, 20))
        
        ttk.Label(form_frame,
                 text="Neues Medikament hinzufügen:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 14, 'bold')).pack(padx=20, pady=10)
        
        # Formular-Felder
        fields_frame = ttk.Frame(form_frame, style='Card.TFrame')
        fields_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(fields_frame, text="Medikamentenname:", 
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=0, column=0, sticky='w', pady=5)
        self.med_name = ttk.Entry(fields_frame, width=30)
        self.med_name.grid(row=0, column=1, sticky='w', pady=5, padx=10)
        
        ttk.Label(fields_frame, text="Dosierung:", 
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=1, column=0, sticky='w', pady=5)
        self.med_dosage = ttk.Entry(fields_frame, width=30)
        self.med_dosage.grid(row=1, column=1, sticky='w', pady=5, padx=10)
        
        ttk.Label(fields_frame, text="Einnahmehäufigkeit:", 
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=2, column=0, sticky='w', pady=5)
        self.med_frequency = ttk.Entry(fields_frame, width=30)
        self.med_frequency.grid(row=2, column=1, sticky='w', pady=5, padx=10)
        
        ttk.Button(form_frame,
                  text="💊 Medikament hinzufügen",
                  command=self.add_medication_gui,
                  style='Primary.TButton').pack(pady=10)
        
        # Medikamenten-Liste
        list_frame = ttk.Frame(main_frame, style='Card.TFrame')
        list_frame.pack(fill='both', expand=True)
        
        ttk.Label(list_frame,
                 text="Meine Medikamente:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light'],
                 font=('Arial', 14, 'bold')).pack(padx=20, pady=10)
        
        self.medications_listbox = tk.Listbox(list_frame,
                                            bg=self.colors['card_bg'],
                                            fg=self.colors['text_light'],
                                            font=('Arial', 11),
                                            selectbackground=self.colors['primary'])
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical')
        self.medications_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.medications_listbox.yview)
        
        self.medications_listbox.pack(side='left', fill='both', expand=True, padx=20, pady=10)
        scrollbar.pack(side='right', fill='y', pady=10)
        
        # Fülle die Liste
        self.populate_medications_list()

    def add_medication_gui(self):
        """Fügt ein Medikament über die GUI hinzu"""
        name = self.med_name.get().strip()
        dosage = self.med_dosage.get().strip()
        frequency = self.med_frequency.get().strip()
        
        if not name:
            messagebox.showwarning("Eingabe fehlt", "Bitte geben Sie einen Medikamentennamen ein.")
            return
        
        if 'medications' not in self.user_profile:
            self.user_profile['medications'] = []
        
        self.user_profile['medications'].append({
            'name': name,
            'dosage': dosage,
            'frequency': frequency,
            'added_date': datetime.now().strftime("%Y-%m-%d")
        })
        
        self.save_user_profile()
        self.populate_medications_list()
        
        # Felder leeren
        self.med_name.delete(0, tk.END)
        self.med_dosage.delete(0, tk.END)
        self.med_frequency.delete(0, tk.END)
        
        messagebox.showinfo("Erfolg", "Medikament wurde hinzugefügt!")

    def populate_medications_list(self):
        """Füllt die Medikamenten-Liste"""
        self.medications_listbox.delete(0, tk.END)
        
        medications = self.user_profile.get('medications', [])
        for med in medications:
            display_text = f"{med['name']} - {med['dosage']} - {med['frequency']}"
            self.medications_listbox.insert(tk.END, display_text)

    def show_user_profile(self):
        """Zeigt das Benutzerprofil"""
        self.clear_content()
        self.update_status("Benutzerprofil - Verwalten Sie Ihre persönlichen Daten")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill='both', expand=True)
        
        # Tab 1: Persönliche Informationen
        personal_frame = ttk.Frame(notebook)
        notebook.add(personal_frame, text='👤 Persönliche Daten')
        
        self.create_personal_info_tab(personal_frame)
        
        # Tab 2: Krankengeschichte
        history_frame = ttk.Frame(notebook)
        notebook.add(history_frame, text='📋 Krankengeschichte')
        
        self.create_medical_history_tab(history_frame)

    def create_personal_info_tab(self, parent):
        """Erstellt den Tab für persönliche Informationen"""
        form_frame = ttk.Frame(parent, style='Card.TFrame')
        form_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        personal_info = self.user_profile.get('personal_info', {})
        
        # Name
        ttk.Label(form_frame, text="Name:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=0, column=0, sticky='w', pady=10, padx=10)
        self.profile_name = ttk.Entry(form_frame, width=30)
        self.profile_name.insert(0, personal_info.get('name', ''))
        self.profile_name.grid(row=0, column=1, sticky='w', pady=10, padx=10)
        
        # Alter
        ttk.Label(form_frame, text="Alter:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=1, column=0, sticky='w', pady=10, padx=10)
        self.profile_age = ttk.Entry(form_frame, width=30)
        self.profile_age.insert(0, str(personal_info.get('age', '')))
        self.profile_age.grid(row=1, column=1, sticky='w', pady=10, padx=10)
        
        # Blutgruppe
        ttk.Label(form_frame, text="Blutgruppe:",
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).grid(row=2, column=0, sticky='w', pady=10, padx=10)
        self.profile_blood = ttk.Entry(form_frame, width=30)
        self.profile_blood.insert(0, personal_info.get('blood_type', ''))
        self.profile_blood.grid(row=2, column=1, sticky='w', pady=10, padx=10)
        
        ttk.Button(form_frame,
                  text="💾 Profil speichern",
                  command=self.save_user_profile_gui,
                  style='Primary.TButton').grid(row=3, column=0, columnspan=2, pady=20)

    def create_medical_history_tab(self, parent):
        """Erstellt den Tab für Krankengeschichte"""
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Vorerkrankungen
        ttk.Label(main_frame, text="Vorerkrankungen:",
                 font=('Arial', 12, 'bold'),
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).pack(anchor='w', pady=(0, 10))
        
        conditions_frame = ttk.Frame(main_frame, style='Card.TFrame')
        conditions_frame.pack(fill='x', pady=(0, 20))
        
        self.conditions_text = scrolledtext.ScrolledText(conditions_frame,
                                                       height=4,
                                                       font=('Arial', 11))
        self.conditions_text.pack(fill='x', padx=10, pady=10)
        
        conditions = self.user_profile.get('medical_history', {}).get('conditions', [])
        self.conditions_text.insert('1.0', '\n'.join(conditions))
        
        # Allergien
        ttk.Label(main_frame, text="Allergien:",
                 font=('Arial', 12, 'bold'),
                 background=self.colors['card_bg'],
                 foreground=self.colors['text_light']).pack(anchor='w', pady=(0, 10))
        
        allergies_frame = ttk.Frame(main_frame, style='Card.TFrame')
        allergies_frame.pack(fill='x', pady=(0, 20))
        
        self.allergies_text = scrolledtext.ScrolledText(allergies_frame,
                                                      height=4,
                                                      font=('Arial', 11))
        self.allergies_text.pack(fill='x', padx=10, pady=10)
        
        allergies = self.user_profile.get('medical_history', {}).get('allergies', [])
        self.allergies_text.insert('1.0', '\n'.join(allergies))
        
        ttk.Button(main_frame,
                  text="💾 Krankengeschichte speichern",
                  command=self.save_medical_history,
                  style='Primary.TButton').pack(pady=10)

    def save_user_profile_gui(self):
        """Speichert das Benutzerprofil über die GUI"""
        self.user_profile['personal_info'] = {
            'name': self.profile_name.get(),
            'age': self.profile_age.get(),
            'blood_type': self.profile_blood.get()
        }
        
        self.save_user_profile()
        messagebox.showinfo("Erfolg", "Profil wurde gespeichert!")

    def save_medical_history(self):
        """Speichert die Krankengeschichte"""
        conditions_text = self.conditions_text.get('1.0', tk.END).strip()
        allergies_text = self.allergies_text.get('1.0', tk.END).strip()
        
        conditions = [c.strip() for c in conditions_text.split('\n') if c.strip()]
        allergies = [a.strip() for a in allergies_text.split('\n') if a.strip()]
        
        if 'medical_history' not in self.user_profile:
            self.user_profile['medical_history'] = {}
        
        self.user_profile['medical_history']['conditions'] = conditions
        self.user_profile['medical_history']['allergies'] = allergies
        
        self.save_user_profile()
        messagebox.showinfo("Erfolg", "Krankengeschichte wurde gespeichert!")

    def show_settings(self):
        """Zeigt die Einstellungen"""
        self.clear_content()
        self.update_status("Einstellungen - Konfigurieren Sie die App")
        
        main_frame = ttk.Frame(self.content_frame)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        text_widget = scrolledtext.ScrolledText(main_frame,
                                              wrap=tk.WORD,
                                              font=('Arial', 12),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'])
        
        settings_info = """
⚙️ EINSTELLUNGEN

📊 App-Informationen:
• Version: 2.1.0
• Entwickelt mit Python und tkinter
• Datenformat: JSON

💾 Datenverwaltung:
• Alle Daten werden lokal gespeichert
• Automatische Sicherung der Benutzerdaten
• Export-Funktion für Gesundheitsdaten

🎨 Anpassungen:
• Dunkles Design für augenschonende Nutzung
• Responsive Benutzeroberfläche
• Intuitive Navigation

🔒 Datenschutz:
• Keine Daten werden an Server gesendet
• Volle Kontrolle über Ihre Gesundheitsdaten
• Lokale Speicherung auf Ihrem Gerät

🆘 Unterstützung:
• Umfassende Hilfefunktionen
• Notfall-Guide immer verfügbar
• Symptom-Checker für erste Einschätzung

⚠️ HINWEIS:
Diese App dient als Informationsquelle und ersetzt keine ärztliche Beratung.
Bei ernsthaften Gesundheitsproblemen konsultieren Sie bitte immer einen Arzt.
        """
        
        text_widget.insert('1.0', settings_info)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True)

    def show_about_dialog(self):
        """Zeigt einen About-Dialog"""
        about_text = """
HealthGuard - Krankheitsinformationssystem

Version 2.1.0
Entwickelt mit Python und tkinter

📞 Support: support@healthguard.app
🌐 Website: www.healthguard.app

Lizenz: Open Source (MIT)
Datenquelle: Medizinische Datenbanken

Diese App dient als Informationsquelle und 
ersetzt keine ärztliche Beratung!
"""
        
        messagebox.showinfo("Über HealthGuard", about_text)

    def show_help(self):
        """Zeigt die Hilfe"""
        help_text = """
HILFE - HEALTHGUARD BEDIENUNG

📋 KRANKHEITEN DURCHSUCHEN:
- Nutzen Sie die Suchleiste für spezifische Krankheiten
- Filtern Sie nach Kategorien für bessere Übersicht
- Klicken Sie auf Krankheiten für detaillierte Informationen

🔍 SYMPTOM-CHECKER:
- Geben Sie Ihre Symptome kommagetrennt ein
- Die App zeigt mögliche Ursachen an
- Klicken Sie auf Krankheiten für mehr Details

🚨 NOTFALL-GUIDE:
- Enthält wichtige Notfallnummern
- Zeigt lebensbedrohliche Symptome
- Bietet Erste-Hilfe Informationen

💊 MEDIKAMENTEN-TRACKER:
- Fügen Sie Ihre Medikamente hinzu
- Verwalten Sie Dosierung und Einnahmezeiten
- Behalten Sie den Überblick über Ihre Medikation

👤 BENUTZERPROFIL:
- Speichern Sie persönliche Gesundheitsdaten
- Dokumentieren Sie Vorerkrankungen und Allergien
- Alle Daten bleiben lokal auf Ihrem Gerät

📊 DASHBOARD:
- Übersicht über Ihre Gesundheitsdaten
- Schnellzugriff auf wichtige Funktionen
- Statistiken und beliebte Krankheiten

TIPP: Nutzen Sie regelmäßig die Suchfunktion 
für aktuelle Gesundheitsinformationen!
"""
        
        # Hilfe in eigenem Fenster anzeigen
        help_window = tk.Toplevel(self.root)
        help_window.title("HealthGuard Hilfe")
        help_window.geometry("600x500")
        help_window.configure(bg=self.colors['background'])
        
        text_widget = scrolledtext.ScrolledText(help_window,
                                              wrap=tk.WORD,
                                              font=('Arial', 11),
                                              bg=self.colors['card_bg'],
                                              fg=self.colors['text_light'])
        text_widget.insert('1.0', help_text)
        text_widget.config(state='disabled')
        text_widget.pack(fill='both', expand=True, padx=20, pady=20)

    def export_data(self):
        """Exportiert alle Daten"""
        filename = f"healthguard_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        export_data = {
            'export_date': datetime.now().isoformat(),
            'app_version': '2.1.0',
            'user_profile': self.user_profile,
            'disease_count': len(self.diseases.get('diseases', [])),
            'categories': self.categories.get('categories', [])
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            messagebox.showinfo("Erfolg", f"Daten wurden exportiert nach:\n{filename}")
        except Exception as e:
            messagebox.showerror("Fehler", f"Export fehlgeschlagen:\n{e}")

    def clear_content(self):
        """Löscht den Content-Bereich"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def update_status(self, message):
        """Aktualisiert die Statusleiste"""
        # Sicherheitsprüfung: Nur aktualisieren, wenn status_label existiert
        if hasattr(self, 'status_label') and self.status_label:
            self.status_label.config(text=message)

    def update_time(self):
        """Aktualisiert die Uhrzeit"""
        current_time = self.get_current_time()
        if hasattr(self, 'time_label') and self.time_label:
            self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)

    def get_current_time(self):
        """Gibt die aktuelle Zeit formatiert zurück"""
        return datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    # Datenmanagement-Methoden
    def load_diseases(self):
        """Lädt die Krankheitsdaten"""
        try:
            if os.path.exists('data/diseases.json') and os.path.getsize('data/diseases.json') > 0:
                with open('data/diseases.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Erstelle Beispieldaten falls Datei nicht existiert
                return self.create_sample_diseases_data()
        except Exception as e:
            print(f"Fehler beim Laden der Krankheitsdaten: {e}")
            return self.create_sample_diseases_data()

    def load_categories(self):
        """Lädt die Kategorien"""
        try:
            if os.path.exists('data/categories.json') and os.path.getsize('data/categories.json') > 0:
                with open('data/categories.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self.create_sample_categories()
        except Exception as e:
            print(f"Fehler beim Laden der Kategorien: {e}")
            return self.create_sample_categories()

    def load_user_profile(self):
        """Lädt das Benutzerprofil"""
        try:
            if os.path.exists('data/user_profile.json') and os.path.getsize('data/user_profile.json') > 0:
                with open('data/user_profile.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                return self.create_default_profile()
        except Exception as e:
            print(f"Fehler beim Laden des Benutzerprofils: {e}")
            return self.create_default_profile()

    def create_sample_diseases_data(self):
        """Erstellt Beispieldaten für Krankheiten"""
        sample_data = {
            "diseases": [
                {
                    "disease_id": "D001",
                    "name": "Diabetes Typ 2",
                    "category": "Chronische Erkrankungen",
                    "overview": "Chronische Stoffwechselerkrankung mit erhöhten Blutzuckerwerten",
                    "symptoms": {
                        "common": [
                            {"symptom": "Vermehrter Durst", "severity": "mittel"},
                            {"symptom": "Häufiges Wasserlassen", "severity": "mittel"},
                            {"symptom": "Müdigkeit", "severity": "mittel"}
                        ],
                        "emergency": [
                            "Extremer Durst und trockener Mund",
                            "Verwirrtheit",
                            "Bewusstlosigkeit"
                        ]
                    },
                    "causes": ["Insulinresistenz", "Genetische Veranlagung"],
                    "prevention": ["Gesunde Ernährung", "Regelmäßige Bewegung"],
                    "treatment": {
                        "medications": [
                            {
                                "name": "Metformin",
                                "type": "Biguanid", 
                                "purpose": "Senkung der Blutzuckerproduktion"
                            }
                        ],
                        "lifestyle": ["Gesunde Ernährung", "Regelmäßige Bewegung"]
                    }
                }
            ]
        }
        
        # Speichere die Beispieldaten
        try:
            with open('data/diseases.json', 'w', encoding='utf-8') as f:
                json.dump(sample_data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Konnte Beispieldaten nicht speichern: {e}")
            
        return sample_data

    def create_sample_categories(self):
        """Erstellt Beispielkategorien"""
        sample_categories = {
            "categories": [
                {
                    "id": "CAT001",
                    "name": "Chronische Erkrankungen",
                    "description": "Langfristige Gesundheitszustände die kontinuierliche Behandlung erfordern"
                }
            ]
        }
        
        try:
            with open('data/categories.json', 'w', encoding='utf-8') as f:
                json.dump(sample_categories, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Konnte Kategorien nicht speichern: {e}")
            
        return sample_categories

    def create_default_profile(self):
        """Erstellt Standard-Benutzerprofil"""
        default_profile = {
            "personal_info": {"name": "", "age": "", "blood_type": ""},
            "medical_history": {"conditions": [], "allergies": []},
            "medications": []
        }
        
        try:
            with open('data/user_profile.json', 'w', encoding='utf-8') as f:
                json.dump(default_profile, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Konnte Benutzerprofil nicht speichern: {e}")
            
        return default_profile

    def save_user_profile(self):
        """Speichert das Benutzerprofil"""
        try:
            with open('data/user_profile.json', 'w', encoding='utf-8') as f:
                json.dump(self.user_profile, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Fehler beim Speichern des Profils: {e}")

def main():
    """Hauptfunktion"""
    try:
        root = tk.Tk()
        app = HealthGuardGUI(root)
        root.mainloop()
    except Exception as e:
        print(f"Fehler beim Starten der App: {e}")
        messagebox.showerror("Fehler", f"Die App konnte nicht gestartet werden:\n{e}")

if __name__ == "__main__":
    main()