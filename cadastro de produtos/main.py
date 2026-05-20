import pyautogui
import pandas as pd
import time

tabela = pd.read_csv("produtos.csv")

#adicionar uma pausa entre as ações do pyautogui
pyautogui.PAUSE = 0.5

#abrir o sistema ( no caso o chrome)
pyautogui.press("win")
time.sleep(1) # dar um tempo pro menu abrir

pyautogui.write("chrome")
time.sleep(0.5) # dar um tempo pro sistema reconhecer o que foi escrito

pyautogui.press("enter")

time.sleep(3) # dar um tempo pro navegador abrir

pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(5) # dar um tempo pro site carregar

pyautogui.click(x=590, y=410) # clicar no meio da tela para tirar o foco da barra de endereços
pyautogui.write("pythonimpressionador@gmail.com")  # escrever o email
pyautogui.press("tab") # passar para o próximo campo
pyautogui.write("Aprendendopython") # escrever a senha
pyautogui.click(x=661, y=567) # clicar no botão de login (pegar posição do botão usando o pegar_posicao.py)

for i in tabela.index:
    pyautogui.click(x=465, y=289) # clicar no campo de código (pegar posição usando o pegar_posicao.py)
    
    pyautogui.hotkey("ctrl", "a") # selecionar tudo para apagar o que tiver no campo de código (caso tenha algo)
    pyautogui.press("backspace") # apagar o que tiver no campo de código

   
    pyautogui.write(str(tabela.loc[i, "codigo"])) # preencher o campo de código
    pyautogui.press("tab") # passar para o próximo campo
    pyautogui.write(str(tabela.loc[i, "marca"])) # preencher o campo de marca
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[i, "tipo"])) # preencher o campo de tipo
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[i, "categoria"])) # preencher o campo de categoria
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[i, "preco_unitario"])) # preencher o campo de preço unitário
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[i, "custo"])) # preencher o campo de custo
    pyautogui.press("tab")
   
    obs = tabela.loc[i, "obs"]
    if not pd.isna(obs): # se tiver um link de imagem
        pyautogui.write(str(obs)) # preencher o campo de link da imagem

    pyautogui.press("tab") # clicar no botão de salvar (que é o mesmo de passar para o próximo campo)
    pyautogui.press("enter") # clicar no botão de salvar

    pyautogui.scroll(5000) # dar scroll para subir a tela e o próximo produto ficar no topo da tela   
    time.sleep(1) # dar um tempo para o sistema processar o cadastro do produto antes de começar a cadastrar o próximo produto   