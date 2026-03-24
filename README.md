# Comunicação Síncrona entre Microsserviços com FastAPI 

Este projeto foi desenvolvido para a disciplina de **Desenvolvimento de APIs e Microsserviços (PTBDAMS)** do curso de TADS - IFSP Pirituba. O objetivo é demonstrar a implementação e os desafios da comunicação síncrona via HTTP entre dois serviços distintos.

---

## Tecnologias Utilizadas

* **Linguagem:** Python 3.12
* **Framework:** FastAPI
* **Comunicação:** HTTPX (Cliente assíncrono)
* **Containerização:** Docker & Docker Compose

---

## Estrutura do Projeto

O sistema é composto por dois microsserviços:

1.  **Catalogo-Service (Porta 8001):** Funciona como a base de dados centralizada de jogos, retornando dados simulados.
2.  **Biblioteca-Service (Porta 8002):** Consome os dados do catálogo para gerenciar a coleção pessoal do usuário.

---

## Como Executar o Projeto

### Pré-requisitos

* Possuir o **Docker Desktop** instalado e rodando.
* Possuir o **Git** instalado para clonar o repositório.

### Passo a Passo

1.  **Clone o repositório** em sua máquina local:
    ```bash
    git clone <https://github.com/martiniheitor/atividade-pratica.git>
    ```

2.  **Navegue** até a pasta raiz do projeto.

3.  Para **subir os serviços**, você pode utilizar um dos dois métodos:
    * **Via Terminal:** Execute o comando abaixo para buildar e subir os containers:
        ```bash
        docker compose up --build
        ```
    * **Via VS Code:** Com o Docker Desktop aberto, abra o arquivo `docker-compose.yml` e clique no botão "Run All Services" que aparece no topo do editor.

> [!TIP]
> ![alt text](image.png)

---

## 🧪 Testando a API

Após os serviços estarem ativos, a comunicação pode ser testada via Browser, Postman ou Insomnia nos seguintes endereços:

* **Buscar item na coleção (Fluxo completo):** `GET http://localhost:9002/colecao/1`
* **Acesso direto ao Catálogo:** `GET http://localhost:9001/jogos/1`
* **Documentação Swagger (Biblioteca):** `http://localhost:9002/docs`

> [!TIP]
> ![alt text](image-1.png)

---

## Simulações de Falhas e Análise de Acoplamento

Para cumprir os requisitos da atividade, realizamos testes para identificar problemas de acoplamento e latência:

### 1. Simulação de Falha na Comunicação
Interrompemos o serviço de catálogo (`docker compose stop catalogo-service`) e tentamos realizar uma busca pela biblioteca.

* **Resultado:** O serviço de biblioteca retorna um erro **503 Service Unavailable**.
* **Conclusão:** Isso prova o acoplamento temporal; o serviço dependente falha se o provedor estiver offline.

### 2. Simulação de Latência (Timeout)
Adicionamos um atraso artificial na resposta do catálogo usando o parâmetro `delay`.

* **Teste:** `http://localhost:9002/colecao/1?delay=5`
* **Resultado:** O serviço de biblioteca interrompe a conexão e retorna **504 Gateway Timeout**.
* **Conclusão:** A espera síncrona trava a execução e pode causar lentidão em cascata.

---

## Questão Teórica: Quais problemas podem ocorrer?

Neste tipo de implementação (comunicação síncrona via REST), os principais problemas são:

1.  **Acoplamento Temporal:** Os serviços precisam estar disponíveis ao mesmo tempo para que a transação ocorra.
2.  **Efeito Cascata:** Se um serviço na ponta da cadeia ficar lento, todos os serviços que dependem dele também ficarão lentos, podendo levar ao esgotamento de recursos do servidor.
3.  **Complexidade de Resiliência:** É necessário implementar padrões como *Retries* e *Circuit Breakers* para evitar que falhas momentâneas de rede derrubem a experiência do usuário.

---

**Desenvolvido por:** Heitor Martini de Oliveira 