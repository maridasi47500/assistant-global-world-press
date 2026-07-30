from translate import Translator
class Mytranslator():
    def __init__(self, to_lang):
        self.to_lang=to_lang
    def translate(self, text):
        translator = Translator(to_lang=self.to_lang)
        translation = translator.translate(text)
        return translation
