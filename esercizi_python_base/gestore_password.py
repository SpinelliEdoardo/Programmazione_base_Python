class GestorePassword:
    def __init__(self, password_corretta):
        self.password_corretta = password_corretta

    def verifica(self, tentativo):
        return tentativo == self.password_corretta

# utilizziamo la classe

sistema = GestorePassword("python123")

# 2. Chiediamo la password all'utente

utente = input("Inserisci la password")

# 3 usiamo il metodo della classe per controllare

if sistema.verifica(utente):
    print("Accesso consentito")
else:
    print("Accesso negato")