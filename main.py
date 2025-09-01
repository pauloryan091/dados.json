from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.storage.jsonstore import JsonStore
import os

# Vai guardar os dados
ARQUIVO_DADOS = "dados.json"

# ==========================
# Tela Inicial
# ==========================
class TelaInicial(Screen):
    def salvar_nome(self):
        nome = self.ids.campo_nome.text.strip()
        if nome:
            store = JsonStore(ARQUIVO_DADOS)
            store.put("usuario", nome=nome)
            self.manager.get_screen("boasvindas").atualizar_mensagem(nome)
            self.manager.current = "boasvindas"

# ==========================
# Tela Boas-Vindas
# ==========================
class TelaBoasVindas(Screen):
    def on_pre_enter(self):
        """Toda vez que entrar, carrega o nome salvo (se existir)."""
        if os.path.exists(ARQUIVO_DADOS):
            store = JsonStore(ARQUIVO_DADOS)
            if store.exists("usuario"):
                nome = store.get("usuario")["nome"]
                self.atualizar_mensagem(nome)

    def atualizar_mensagem(self, nome):
        self.ids.mensagem.text = f"Bem-vindo, {nome}!"

# ==========================
# Gerenciador de Telas
# ==========================
class Gerenciador(ScreenManager):
    pass

# ==========================
# Aplicativo
# ==========================
class MeuApp(App):
    def build(self):
        return Gerenciador()

if __name__ == "__main__":
    MeuApp().run()
