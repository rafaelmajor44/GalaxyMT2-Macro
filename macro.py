import time
import pydirectinput
import keyboard
import pygetwindow as gw
import sys
import ctypes

# ==================== CONFIGURAÇÃO ====================
WINDOW_PARTIAL_TITLE = "GalaxyMT2"
MANTER_ESPACO_PRESSIONADO = True  # Estado inicial do Espaço
TECLA_CAPAS = "1"  # Tecla para puxar capas da bravura
TECLA_STOP = "+"  # Tecla para parar o script
TECLA_PAUSE = "-"  # Tecla para pausar/resumir o script
TECLA_ALTERNAR_ESPACO = "~"  # Tecla para alternar o estado do espaço
TECLA_APANHAR_DROPS = "z"  # Tecla para apanhar drops
# ======================================================

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    print("[ERRO] Este script PRECISA de ser executado como Administrador!")
    print("Por favor, abre o VS Code/Terminal como Administrador.")
    sys.exit()

window = None
for w in gw.getAllTitles():
    if WINDOW_PARTIAL_TITLE.lower() in w.lower():
        window = gw.getWindowsWithTitle(w)[0]
        break

if window:
    try:
        window.restore()
        window.activate()
        time.sleep(1)
        print(f"Foco garantido na janela: {window.title}")
        pydirectinput.click(window.left + 200, window.top + 200)
        time.sleep(0.5)
    except Exception as e:
        print(f"Não foi possível ativar a janela. Erro: {e}")
else:
    print(f"Nenhuma janela contendo '{WINDOW_PARTIAL_TITLE}' foi encontrada.")
    sys.exit()

print("=" * 50)
print("Macro Ativa.")
print("Controles:")
print(f"  '{TECLA_PAUSE}' -> Pausar / Resumir Macro")
print(f"  '{TECLA_ALTERNAR_ESPACO}' -> Ligar / Desligar Espaço Automático")
print(f"  '{TECLA_STOP}' -> Parar Script")
print("=" * 50)

running = True
paused = False

pydirectinput.PAUSE = 0.05 

# Estado inicial do espaço
if MANTER_ESPACO_PRESSIONADO:
    print("-> Espaço: LIGADO")
    pydirectinput.keyDown("space")
else:
    print("-> Espaço: DESLIGADO")

while running:
    # 1. Parar Script (+)
    if keyboard.is_pressed(TECLA_STOP):
        print("A parar o script...")
        running = False
        break
        
    # 2. Pausar/Resumir Macro (-)
    if keyboard.is_pressed(TECLA_PAUSE):
        paused = not paused
        if paused:
            print("Macro PAUSADA.")
            if MANTER_ESPACO_PRESSIONADO:
                pydirectinput.keyUp("space")
        else:
            print("Macro RETOMADA.")
            if MANTER_ESPACO_PRESSIONADO:
                pydirectinput.keyDown("space")
        time.sleep(0.5) # Debounce

    # 3. Alternar Espaço Dinamicamente (*)
    if keyboard.is_pressed(TECLA_ALTERNAR_ESPACO):
        MANTER_ESPACO_PRESSIONADO = not MANTER_ESPACO_PRESSIONADO
        if MANTER_ESPACO_PRESSIONADO:
            print("-> Espaço Alterado para: LIGADO")
            if not paused: # Só pressiona se a macro não estiver pausada
                pydirectinput.keyDown("space")
        else:
            print("-> Espaço Alterado para: DESLIGADO")
            pydirectinput.keyUp("space")
        time.sleep(0.5) # Debounce

    # Execução das teclas de ataque
    if not paused:
        try:
            pydirectinput.press(TECLA_CAPAS)
            pydirectinput.press(TECLA_APANHAR_DROPS)
            time.sleep(0.05)
        except Exception as e:
            print(f"Erro ao enviar input: {e}")

# Limpeza ao fechar
pydirectinput.keyUp("space")
print("Script terminado com sucesso.")