import pyautogui
import time
import pandas 

#Processo de entrada para o destino(site)
pyautogui.PAUSE = 0.5
pyautogui.press("win")
pyautogui.write("google chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

#Fazendo autenticação dentro do site
time.sleep(3)
pyautogui.press("tab")
pyautogui.write("rico.set06@gmail.com")
pyautogui.press("tab")
pyautogui.write("123456")
pyautogui.press("enter")

#Navegação até a área de emissão de notas fiscais
tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:

    pyautogui.PAUSE
    
    pyautogui.click(x=855, y=323)

    codigo = str(tabela.loc[linha , "codigo"])
    pyautogui.write(codigo)

    pyautogui.press("tab")
    marca = tabela.loc[linha , "marca"]
    pyautogui.write(marca)

    pyautogui.press("tab")
    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)

    pyautogui.press("tab")
    categoria = str(tabela.loc[linha , "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha , "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab")
    custo = str(tabela.loc[linha , "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab")
    obs = str(tabela.loc[linha , "obs"])
    if obs != "nan":
        pyautogui.write(obs)

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(1000)








