# 🛡️ Simulando um Malware de Captura de Dados Simples em Python e Aprendendo a se Proteger

---

## 🛠️ Ferramentas e Ambiente

* **Ambiente:** Visual Studio Code
* **Linguagem:** Python
* **Bibliotecas:**
  * `cryptography.fernet` — Criptografia
  * `os` — Navegação em diretórios (`os.walk`, `os.path.join`)
  * `pynput` — Monitoramento de eventos no teclado

---

## 🚀 Passo a Passo

### 1. Ransomware Simulado (Criptografia e Descriptografia)

O código utiliza a classe `Fernet` para gerar uma chave secreta (`chave.key`), e criptografar ou restaurar os arquivos encontrados.

* **Geração e carregamento da chave:** `Fernet.generate_key()` cria a chave salva em `chave.key` (modo binário `"wb"`). Sem essa chave, não é possível recuperar os dados.
* **Localização dos arquivos:** a função `encontrar_arquivos()` usa `os.walk()` para listar o diretório alvo, ignorando `ransomware.py` e arquivos `.key`.
* **Criptografia / Descriptografia:** as funções leem os bytes originais (`"rb"`), aplicam `f.encrypt()` ou `f.decrypt()` e sobrescrevem o próprio arquivo (`"wb"`).


### 2. Keylogger Simulado (Captura de Teclado)

O código importa `keyboard` do módulo `pynput` para registrar teclas pressionadas em um arquivo local (`keylog.txt`).

* **Filtro de teclas (`IGNORAR`):** um conjunto (`set`) com modificadores como `shift`, `ctrl`, `alt`, `caps_lock` e `cmd` para evitar registros desnecessários.
* **Tratamento de eventos (`on_press`):** grava `key.char` quando disponível; se ocorrer `AttributeError` (teclas especiais), trata `space`, `enter`, `tab`, `backspace` e `esc`.
* **Execução:** `keyboard.Listener(on_press=on_press)` junto com `listener.join()` mantém script rodando.

---

## 🛡️ Como Prevenir e Mitigar

* **Backups Versionados e Isolados:** Manter cópias de segurança protegidas contra alteração local é a principal defesa contra perda de dados por criptografia.
* **Antivírus e EDR:** Monitorar comportamentos suspeitos, como alteração em massa de arquivos ou criação inesperada de chaves e logs.
* **Sandboxing e Isolamento:** Executar testes apenas em VMs descartáveis, sem pastas compartilhadas ou credenciais reais, revertendo o *snapshot* ao final.
* **Privilégio Mínimo e Atualizações:** Reduzir permissões administrativas e manter sistema e bibliotecas sempre atualizados.
* **Firewall e Controle de Rede:** Restringir conexões de saída para impedir exfiltração não autorizada de dados.

---

## 📚 Referências

* [Digital Innovation One (DIO)](https://www.dio.me/)
* Documentação da biblioteca [`cryptography` (Fernet)](https://cryptography.io/)
* Documentação da biblioteca [`pynput`](https://pynput.readthedocs.io/)