# 📱 Auto Reels Bot (Vertical & Horizontal)

Este projeto é uma automação simples feita em Python para **interagir automaticamente com vídeos (Reels)**, simulando cliques e teclas para navegar entre conteúdos.

Existem duas versões do sistema:

* **Vertical** → pensado para Reels no formato padrão (rolagem vertical)
* **Horizontal** → pensado para quando os vídeos estão sendo navegados lateralmente (seta direita)

---

## 🚀 Para que serve

O objetivo do projeto é automatizar ações repetitivas como:

* Avançar vídeos automaticamente
* Simular interação contínua
* Testar comportamento de interfaces
* Uso em estudos de automação com `pyautogui`

---

## ⚙️ Como funciona

O sistema utiliza a biblioteca `pyautogui` para:

* Clicar em uma posição específica da tela (onde o vídeo está)
* Enviar comandos do teclado (ex: seta direita ou tecla "down")
* Esperar um tempo definido entre cada ação

### 🔄 Fluxo básico:

1. O usuário inicia o programa
2. O sistema aguarda alguns segundos (tempo pra você posicionar a tela)
3. Entra em um loop:

   * Clica no vídeo (pra garantir foco)
   * Executa um comando (ex: passar vídeo)
   * Aguarda o tempo definido
4. Repete enquanto estiver ativo

---

## 🖥️ Interface

A versão com interface (Tkinter) possui:

* Botão **Iniciar**
* Botão **Parar**
* Status em tempo real (Rodando / Parado)

Isso permite controlar a automação sem precisar fechar o programa.

---

## 📂 Estrutura do projeto

```
/projeto
 ├── vertical.py
 ├── horizontal.py
 └── README.md
```

---

## 🧠 Configuração de coordenadas

As posições de clique são definidas manualmente no código:

```python
x, y = 1308, 560
```

📌 Você deve ajustar isso de acordo com sua tela.

Dica para descobrir posição do mouse:

```python
import pyautogui
print(pyautogui.position())
```

---

## ⏱️ Tempo entre ações

O tempo de espera é configurado aqui:

```python
time.sleep(10)
```

👉 Aumente se quiser assistir mais tempo
👉 Diminua se quiser passar mais rápido

---

## 🛠️ Como instalar na sua máquina

### 1. Instalar Python

Baixe e instale:
https://www.python.org/

⚠️ Marque a opção **"Add Python to PATH"**

---

### 2. Instalar dependências

Abra o terminal (CMD ou PowerShell) e rode:

```bash
pip install pyautogui
```

---

### 3. Rodar o projeto

Entre na pasta do projeto e execute:

```bash
python vertical.py
```

ou

```bash
python horizontal.py
```

---

## 📦 Gerar executável (.exe)

Se quiser transformar em app:

### Instalar PyInstaller:

```bash
python -m pip install pyinstaller
```

### Gerar o executável:

```bash
python -m PyInstaller --onefile --noconsole vertical.py
```

ou

```bash
python -m PyInstaller --onefile --noconsole horizontal.py
```

---

### 📁 Onde fica o .exe

```
/dist/vertical.exe
/dist/horizontal.exe
```

---

## ⚠️ Observações importantes

* Não mexa no mouse enquanto estiver rodando
* Funciona baseado em posição fixa da tela
* Pode variar dependendo da resolução/monitor
* Use com responsabilidade

---



