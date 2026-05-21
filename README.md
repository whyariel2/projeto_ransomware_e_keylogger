# 🔐 Projeto: Simulação de Malware com Python (Ransomware e Keylogger)

Este projeto tem como objetivo demonstrar, em ambiente controlado e para fins educacionais, o funcionamento básico de técnicas utilizadas por malwares do tipo **Ransomware** e **Keylogger**, utilizando Python.

O laboratório foi desenvolvido com foco em aprendizado prático de cibersegurança, permitindo compreender tanto o comportamento ofensivo dessas ameaças quanto as estratégias defensivas utilizadas para mitigá-las.

Foram implementados dois cenários principais:

* Simulação de ransomware com criptografia e descriptografia de arquivos;
* Simulação de keylogger com captura de teclas e armazenamento em logs.

⚠️ Todo o projeto foi desenvolvido exclusivamente para estudo em ambiente seguro e isolado.

---

## 🛠️ Tecnologias Utilizadas

* Python 3.14
* Biblioteca `os`
* Biblioteca `cryptography`
* Biblioteca `pynput`

---

## 📂 Estrutura do Projeto

```bash
projeto_ransomware_e_keylogger/
│
├── ransomware/
│   ├── files/
│   │   ├── banana.txt
│   │   ├── potato.txt
│   │   └── ...
│   │
│   ├── ransomware.py
│   └── decrypt.py
│
├── keylogger/
│   ├── logs/
│   │
│   └── keylogger.py
│
└── README.md
```

---

## 🧪 1. Simulação de Ransomware

### 🎯 Objetivo

Simular o comportamento básico de um ransomware, realizando:

* Localização automática de arquivos;
* Criptografia dos arquivos encontrados;
* Geração de mensagem de resgate;
* Processo de descriptografia utilizando chave gerada.

---

### ⚙️ Funcionamento

O script `ransomware.py`:

1. Localiza os arquivos e pastas da pasta atual onde o script se encontra;
2. Criptografa os arquivos utilizando uma chave gerada;
3. Cria um arquivo `READ_ME.txt` simulando uma mensagem de resgate.

O script `decrypt.py`:

1. Utiliza a chave gerada anteriormente;
2. Realiza a descriptografia dos arquivos;
3. Restaura os arquivos originais.

---

## ⌨️ 2. Simulação de Keylogger

### 🎯 Objetivo

Demonstrar o funcionamento básico de um keylogger para fins educacionais, registrando teclas digitadas em um arquivo de log.

---

### ⚙️ Funcionamento

O script `keylogger.py`:

1. Captura teclas digitadas pelo usuário;
2. Realiza tratamento de teclas especiais;
3. Armazena os dados em arquivo `log.txt` na pasta `logs/`.

A implementação utiliza a biblioteca `pynput.keyboard`.

---

### ⚠️ Aviso Legal

Este projeto foi desenvolvido exclusivamente para fins educacionais e de pesquisa em cibersegurança.

Não deve ser utilizado contra sistemas reais, ambientes de terceiros ou qualquer infraestrutura sem autorização explícita.

O uso indevido das técnicas apresentadas pode violar leis e políticas de segurança.
