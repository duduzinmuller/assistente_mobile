#!/usr/bin/env python3

import speech_recognition as sr
import pyttsx3
import os
import sys
import subprocess
import platform
import webbrowser
from datetime import datetime
import psutil
import random
import time

class AssistenteVozCelular:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

        self.engine = pyttsx3.init()
        self.configurar_voz()

        self.sistema = platform.system()
        self.apps = self.configurar_apps_celular()
        self.nome_usuario = "Mestre Eduardo"

    def obter_saudacao_periodo(self):
        hora = datetime.now().hour
        if 5 <= hora < 12:
            return f"Bom dia, {self.nome_usuario}"
        elif 12 <= hora < 18:
            return f"Boa tarde, {self.nome_usuario}"
        else:
            return f"Boa noite, {self.nome_usuario}"

    def configurar_voz(self):
        voices = self.engine.getProperty('voices')

        for voice in voices:
            if 'portuguese' in voice.name.lower() or 'brasil' in voice.name.lower():
                self.engine.setProperty('voice', voice.id)
                break

        self.engine.setProperty('rate', 180)
        self.engine.setProperty('volume', 0.9)

    def configurar_apps_celular(self):
        return {
            'whatsapp': 'com.whatsapp',
            'telegram': 'org.telegram.messenger',
            'instagram': 'com.instagram.android',
            'twitter': 'com.twitter.android',
            'facebook': 'com.facebook.katana',
            'youtube': 'com.google.android.youtube',
            'spotify': 'com.spotify.music',
            'discord': 'com.discord',
            'chrome': 'com.android.chrome',
            'firefox': 'org.mozilla.firefox',
            'navegador': 'com.android.browser',
        }

    def falar(self, texto):
        print(f"🤖 Assistente: {texto}")
        self.engine.say(texto)
        self.engine.runAndWait()

    def ouvir(self):
        with self.microphone as source:
            print("\n🎤 Ouvindo...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)

            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                print("🔄 Processando...")

                comando = self.recognizer.recognize_google(audio, language='pt-BR')
                print(f"👤 Você disse: {comando}")
                return comando.lower()

            except sr.WaitTimeoutError:
                print("⏱️  Tempo esgotado. Nenhum som detectado.")
                return None
            except sr.UnknownValueError:
                print("❌ Não consegui entender o que você disse.")
                return None
            except sr.RequestError:
                print("❌ Erro ao conectar ao serviço de reconhecimento de voz.")
                return None

    def abrir_app(self, app_nome):
        if app_nome in self.apps:
            self.falar(f"Abrindo {app_nome}")
            try:
                package = self.apps[app_nome]
                subprocess.run(['am', 'start', '-n', f'{package}/.MainActivity'], check=False)
                return True
            except Exception as e:
                self.falar(f"Erro ao abrir {app_nome}")
                print(f"Erro: {e}")
                return False
        else:
            self.falar(f"Desculpe, não sei como abrir {app_nome}")
            return False

    def fechar_app(self, app_nome):
        if app_nome in self.apps:
            self.falar(f"Fechando {app_nome}")
            try:
                package = self.apps[app_nome]
                subprocess.run(['am', 'force-stop', package], check=False)
                return True
            except Exception as e:
                self.falar(f"Erro ao fechar {app_nome}")
                print(f"Erro: {e}")
                return False
        else:
            self.falar(f"Desculpe, não sei como fechar {app_nome}")
            return False

    def bloquear_tela(self):
        self.falar("Bloqueando a tela")
        subprocess.run(['input', 'keyevent', '26'], check=False)

    def aumentar_volume(self):
        self.falar("Aumentando o volume")
        subprocess.run(['input', 'keyevent', '24'], check=False)

    def diminuir_volume(self):
        self.falar("Diminuindo o volume")
        subprocess.run(['input', 'keyevent', '25'], check=False)

    def silenciar_volume(self):
        self.falar("Silenciando")
        subprocess.run(['input', 'keyevent', '164'], check=False)

    def que_horas_sao(self):
        agora = datetime.now()
        horas = agora.strftime("%H:%M")
        self.falar(f"São {horas}")

    def que_dia_e_hoje(self):
        agora = datetime.now()
        dias_semana = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo']
        dia_semana = dias_semana[agora.weekday()]
        data = agora.strftime("%d de %B de %Y")
        self.falar(f"Hoje é {dia_semana}, dia {data}")

    def info_sistema(self):
        try:
            cpu = psutil.cpu_percent(interval=1)
            memoria = psutil.virtual_memory().percent

            self.falar(f"Uso da CPU: {cpu} por cento. Uso da memória: {memoria} por cento.")
            print(f"\n💻 INFORMAÇÕES DO SISTEMA:")
            print(f"  CPU: {cpu}%")
            print(f"  Memória: {memoria}%")
        except Exception as e:
            self.falar("Erro ao obter informações do sistema")
            print(f"Erro: {e}")

    def contar_piada(self):
        piadas = [
            "Por que o Python foi ao médico? Porque estava com problemas de sintaxe!",
            "Por que os programadores preferem o modo escuro? Porque a luz atrai bugs!",
            "O que o Java disse para o C? Você não tem classe!",
            "Por que o celular foi ao psicólogo? Porque tinha muitos problemas internos!",
            "Qual é o cantor favorito dos programadores? Loop Fiasco!",
        ]
        self.falar(random.choice(piadas))

    def abrir_url(self, url):
        self.falar("Abrindo URL")
        subprocess.run(['am', 'start', '-a', 'android.intent.action.VIEW', '-d', url], check=False)

    def pesquisar_google(self, termo):
        self.falar(f"Pesquisando {termo} no Google")
        url = f"https://www.google.com/search?q={termo}"
        subprocess.run(['am', 'start', '-a', 'android.intent.action.VIEW', '-d', url], check=False)

    def pesquisar_youtube(self, termo):
        self.falar(f"Pesquisando {termo} no YouTube")
        url = f"https://www.youtube.com/results?search_query={termo}"
        subprocess.run(['am', 'start', '-a', 'android.intent.action.VIEW', '-d', url], check=False)

    def processar_comando(self, comando):
        if not comando:
            return True

        if "desligar" in comando or "desliga" in comando:
            self.falar("Desligando o celular")
            subprocess.run(['reboot', '-p'], check=False)
            return False

        elif "bloquear" in comando or "travar" in comando:
            self.bloquear_tela()

        elif "abrir" in comando or "abre" in comando:
            for app in self.apps.keys():
                if app in comando:
                    self.abrir_app(app)
                    break
            else:
                self.falar("Não identifiquei qual aplicativo você quer abrir.")

        elif "fechar" in comando or "fecha" in comando:
            for app in self.processos.keys():
                if app in comando:
                    self.fechar_app(app)
                    break
            else:
                self.falar("Não identifiquei qual aplicativo você quer fechar.")

        elif "pesquisar no google" in comando or "buscar no google" in comando:
            termo = comando.replace("pesquisar no google", "").replace("buscar no google", "").strip()
            if termo:
                self.pesquisar_google(termo)
            else:
                self.falar("O que você quer pesquisar?")

        elif "pesquisar no youtube" in comando or "buscar no youtube" in comando:
            termo = comando.replace("pesquisar no youtube", "").replace("buscar no youtube", "").strip()
            if termo:
                self.pesquisar_youtube(termo)
            else:
                self.falar("O que você quer pesquisar?")

        elif "que horas são" in comando or "horas" in comando:
            self.que_horas_sao()

        elif "que dia é hoje" in comando or "data" in comando:
            self.que_dia_e_hoje()

        elif "aumentar volume" in comando:
            self.aumentar_volume()

        elif "diminuir volume" in comando or "abaixar volume" in comando:
            self.diminuir_volume()

        elif "silenciar" in comando or "mudo" in comando:
            self.silenciar_volume()

        elif "informações" in comando or "info" in comando:
            self.info_sistema()

        elif "olá" in comando or "oi" in comando:
            periodo = self.obter_saudacao_periodo()
            saudacoes = [
                f"{periodo}! Como posso ajudá-lo?",
                f"{periodo}! Estou às suas ordens!",
                f"{periodo}! Pronto para atendê-lo!"
            ]
            self.falar(random.choice(saudacoes))

        elif "como você está" in comando or "tudo bem" in comando:
            self.falar(f"Estou funcionando perfeitamente, {self.nome_usuario}!")

        elif "qual é o seu nome" in comando or "quem é você" in comando:
            self.falar(f"Sou seu assistente pessoal, {self.nome_usuario}")

        elif "contar piada" in comando:
            self.contar_piada()

        elif "ajuda" in comando or "comandos" in comando:
            self.mostrar_ajuda()

        elif "sair" in comando or "encerrar" in comando or "tchau" in comando:
            despedidas = [
                f"Até logo, {self.nome_usuario}!",
                f"Encerrando, {self.nome_usuario}!",
                f"Até breve!"
            ]
            self.falar(random.choice(despedidas))
            return False

        else:
            self.falar("Desculpe, não entendi o comando.")

        return True

    def mostrar_ajuda(self):
        comandos = [
            "Abrir: WhatsApp, Telegram, Instagram, Twitter, Facebook, YouTube, Spotify, Discord, Chrome, Firefox",
            "Fechar: [nome do app]",
            "Pesquisar no Google/YouTube: [termo]",
            "Que horas são / Que dia é hoje",
            "Aumentar/Diminuir/Silenciar volume",
            "Bloquear tela",
            "Informações do sistema",
            "Contar piada",
            "Ajuda / Comandos",
            "Sair"
        ]

        print("\n📋 COMANDOS DISPONÍVEIS:")
        for cmd in comandos:
            print(f"  • {cmd}")

        self.falar("Mostrei os comandos disponíveis.")

    def executar(self):
        saudacao = self.obter_saudacao_periodo()
        self.falar(f"{saudacao}! Assistente de voz iniciado. Diga ajuda para ver os comandos.")

        continuar = True
        while continuar:
            try:
                comando = self.ouvir()
                continuar = self.processar_comando(comando)
            except KeyboardInterrupt:
                self.falar("Encerrando o assistente.")
                break
            except Exception as e:
                print(f"❌ Erro: {e}")
                continuar = True


def main():
    print("="*60)
    print("🤖 ASSISTENTE DE VOZ PARA CELULAR (TERMUX)")
    print("="*60)
    print("\n⚠️  REQUISITOS NO TERMUX:")
    print("  pkg install python-dev libffi-dev openssl")
    print("  pip install SpeechRecognition pyttsx3 pyaudio psutil")
    print("\n💡 CONFIGURAÇÃO:")
    print("  1. Permita acesso ao microfone do celular")
    print("  2. Execute: python assistente_termux.py")
    print("="*60)

    try:
        assistente = AssistenteVozCelular()
        assistente.executar()
    except Exception as e:
        print(f"\nErro ao iniciar: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
