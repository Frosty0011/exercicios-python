# Classe base
class ArquivoMidia:
    def tocar(self):
        print("Tocando mídia genérica...")
        
class ArquivoAudio(ArquivoMidia):
    def tocar(self):
        print("Tocando áudio...")