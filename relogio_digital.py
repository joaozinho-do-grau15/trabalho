import tkinter as tk
from tkinter import font as tkFont
from datetime import datetime
import pytz

class DigitalClockApp:
    """
    Aplicação de relógio digital que exibe a hora atual
    em diferentes fusos horários.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("🕐 Relógio Digital - Múltiplos Fusos Horários")
        self.root.geometry("900x500")
        self.root.configure(bg="#1e1e1e")
        self.root.resizable(True, True)
        
        # Fusos horários selecionados
        self.timezones = [
            ("São Paulo (Brasil)", "America/Sao_Paulo"),
            ("Nova York (EUA)", "America/New_York"),
            ("Londres (UK)", "Europe/London"),
            ("Tóquio (Japão)", "Asia/Tokyo"),
            ("Sydney (Austrália)", "Australia/Sydney"),
            ("Dubai (EAU)", "Asia/Dubai"),
        ]
        
        # Dicionário para armazenar labels de relógio
        self.clock_labels = {}
        
        # Setup da interface
        self.setup_ui()
        
        # Iniciar atualização de hora
        self.update_time()
    
    def setup_ui(self):
        """Configura a interface da aplicação."""
        
        # Header
        header_frame = tk.Frame(self.root, bg="#2d2d2d", pady=15)
        header_frame.pack(fill=tk.X)
        
        header_label = tk.Label(
            header_frame,
            text="⏰ RELÓGIO DIGITAL - FUSOS HORÁRIOS",
            font=("Arial", 20, "bold"),
            bg="#2d2d2d",
            fg="#00ff41"
        )
        header_label.pack()
        
        # Container para os relógios
        clocks_frame = tk.Frame(self.root, bg="#1e1e1e")
        clocks_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Criar relógios para cada fuso horário
        for i, (city, timezone) in enumerate(self.timezones):
            self.create_clock_widget(clocks_frame, city, timezone, i)
        
        # Footer
        footer_frame = tk.Frame(self.root, bg="#2d2d2d", pady=10)
        footer_frame.pack(fill=tk.X)
        
        footer_label = tk.Label(
            footer_frame,
            text="Atualizado em tempo real | Python + Tkinter",
            font=("Arial", 10),
            bg="#2d2d2d",
            fg="#888888"
        )
        footer_label.pack()
    
    def create_clock_widget(self, parent, city, timezone, position):
        """Cria um widget de relógio para um fuso horário específico."""
        
        # Frame do relógio
        clock_frame = tk.Frame(parent, bg="#2d2d2d", relief=tk.RAISED, bd=2)
        
        # Posição em grid (3 colunas, 2 linhas)
        row = position // 3
        col = position % 3
        clock_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
        
        # Configurar grid weights
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        # Nome da cidade
        city_label = tk.Label(
            clock_frame,
            text=city,
            font=("Arial", 12, "bold"),
            bg="#2d2d2d",
            fg="#00ff41",
            pady=5
        )
        city_label.pack()
        
        # Relógio digital
        clock_display = tk.Label(
            clock_frame,
            text="00:00:00",
            font=("Courier New", 36, "bold"),
            bg="#1e1e1e",
            fg="#00ff41",
            pady=15,
            padx=20,
            relief=tk.SUNKEN,
            bd=3
        )
        clock_display.pack(pady=10, padx=10, fill=tk.X)
        
        # Data
        date_label = tk.Label(
            clock_frame,
            text="00/00/0000",
            font=("Arial", 10),
            bg="#2d2d2d",
            fg="#cccccc",
            pady=5
        )
        date_label.pack()
        
        # Armazenar referências
        self.clock_labels[timezone] = {
            "time": clock_display,
            "date": date_label
        }
    
    def update_time(self):
        """Atualiza a hora de todos os relógios."""
        
        for timezone, labels in self.clock_labels.items():
            # Obter hora atual no fuso horário
            tz = pytz.timezone(timezone)
            now = datetime.now(tz)
            
            # Formatar hora
            time_str = now.strftime("%H:%M:%S")
            date_str = now.strftime("%d/%m/%Y")
            
            # Atualizar labels
            labels["time"].config(text=time_str)
            labels["date"].config(text=date_str)
        
        # Agendar próxima atualização (a cada 1000ms = 1 segundo)
        self.root.after(1000, self.update_time)
    
    def run(self):
        """Inicia a aplicação."""
        self.root.mainloop()


class SimpleDigitalClock:
    """
    Versão simples do relógio digital que mostra
    apenas a hora do sistema.
    """
    
    def __init__(self, root):
        self.root = root
        self.root.title("🕐 Relógio Digital Simples")
        self.root.geometry("500x300")
        self.root.configure(bg="#000000")
        self.root.resizable(False, False)
        
        # Title
        title = tk.Label(
            self.root,
            text="HORA ATUAL",
            font=("Arial", 20, "bold"),
            bg="#000000",
            fg="#00ff00"
        )
        title.pack(pady=20)
        
        # Clock display
        self.time_label = tk.Label(
            self.root,
            text="00:00:00",
            font=("Courier New", 80, "bold"),
            bg="#000000",
            fg="#00ff00"
        )
        self.time_label.pack(pady=20)
        
        # Date display
        self.date_label = tk.Label(
            self.root,
            text="00/00/0000",
            font=("Arial", 18),
            bg="#000000",
            fg="#00ff00"
        )
        self.date_label.pack(pady=10)
        
        # Iniciar atualização
        self.update_time()
    
    def update_time(self):
        """Atualiza a hora exibida."""
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        date_str = now.strftime("%d/%m/%Y")
        
        self.time_label.config(text=time_str)
        self.date_label.config(text=date_str)
        
        self.root.after(1000, self.update_time)
    
    def run(self):
        """Inicia a aplicação."""
        self.root.mainloop()


def main():
    """Função principal."""
    print("\n" + "=" * 50)
    print("🕐 RELÓGIO DIGITAL - MENU PRINCIPAL")
    print("=" * 50)
    print("1. Relógio Simples (hora do sistema)")
    print("2. Relógio com Múltiplos Fusos Horários")
    print("3. Sair")
    print("=" * 50)
    
    choice = input("Escolha uma opção (1-3): ").strip()
    
    if choice == "1":
        root = tk.Tk()
        app = SimpleDigitalClock(root)
        app.run()
    
    elif choice == "2":
        root = tk.Tk()
        app = DigitalClockApp(root)
        app.run()
    
    elif choice == "3":
        print("Até logo! 👋\n")
    
    else:
        print("❌ Opção inválida!\n")
        main()


if __name__ == "__main__":
    main()
