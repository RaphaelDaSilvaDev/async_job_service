# 📨 Async Job Service

![Python](https://img.shields.io/badge/python-3.14+-blue)
![Docker](https://img.shields.io/badge/Docker-20.10-blue?logo=docker&logoColor=white)
![RabbitMQ](https://img.shields.io/badge/RabbitMQ-3.12-orange)
![Status](https://img.shields.io/badge/Status-Em%20Desenvolvimento-yellow)

Microserviço responsável por processar jobs assíncronos de envio de emails.  
Recebe eventos via **RabbitMQ** e envia emails usando **SMTP**, incluindo suporte a templates HTML.

---


## ⚙️ Tecnologias Utilizadas

- Python 3.14+  
- RabbitMQ  
- aio-pika  
- aiosmtplib  
- Pydantic  
- Jinja2  

---

## 📦 Funcionalidades

- Conexão robusta com RabbitMQ  
- Validação de payload com **Pydantic**  
- Suporte a diferentes tipos de jobs de email:  
  - `verify_email`  
  - `reset_password`  
- Tratamento de mensagens inválidas → encaminhadas para DLQ (`email_queue_dlq`)  
- Suporte a templates HTML via Jinja2  
- Retry de mensagens em caso de erro temporário  

---

💡 Exemplo de Payload
```json
Verify Email:
{
  "type": "verify_email",
  "email": "usuario@exemplo.com",
  "name": "Usuario Exemplo",
  "code": "123456",
}
```
```json
Reset Password:
{
  "type": "reset_password",
  "email": "usuario@exemplo.com",
  "name": "Usuario Exemplo",
  "token": "abc123",
}
```
---
## 📄 Templates de Email

* Local: `src/templates/`
* Formato: `HTML`

<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Verificação de Email</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f6f6f6;
            margin: 0;
            padding: 0;
        }
        .container {
        	display: flex;
            flex-direction: column;
            max-width: 600px;
            margin: 40px auto;
            background-color: #ffffff;
            border-radius: 8px;
            padding: 30px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        h1 {
            color: #4CAF50;
        }
        p {
            font-size: 16px;
            color: #333333;
        }
        .code {
            display: flex;
            justify-self: center;
    		align-self: center;
            background-color: #f0f0f0;
            padding: 10px 15px;
            border-radius: 4px;
            font-weight: bold;
            font-size: 18px;
            letter-spacing: 2px;
            margin: 20px 0;
        }
        .footer {
            font-size: 12px;
            color: #999999;
            margin-top: 30px;
            text-align: center;
        }
        .button {
            display: flex;
            align-self: center;
            background-color: #4CAF50;
            color: white;
            text-decoration: none;
            padding: 12px 20px;
            border-radius: 4px;
            margin-top: 20px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Olá, {{name}}!</h1>
        <p>Você solicitou a verificação da sua conta. Use o código abaixo para continuar:</p>
        <div class="code">{{code}}</div>
        <p>Se você não solicitou este código, ignore este email.</p>
        <a class="button">Confirmar Email</a>
        <div class="footer">
            &copy; 2025 Async Job Service. Todos os direitos reservados.
        </div>
    </div>
</body>
</html>

---

### 🔗 Integração com outros serviços

O Auth Service (ou outros microsserviços) pode enviar mensagens para a fila email_queue para disparar emails de verificação ou reset de senha.

---

## 🚀 Setup

1. Clone o repositório:

```bash
Clone o repositório

git clone https://github.com/RaphaelDaSilvaDev/async_job_service
cd HabitSync-Backend

Crie o arquivo .env usando o .env-example
```

### 🐳 Rodando com Docker

```bash
1️⃣ Faça o build da aplicação

docker compose up --build

Isso irá:
Construir a imagem do microserviço (Aynsc Job Service)
Subir um container RabbitMQ

Portas 5672 e 15672 (RabbitMQ)
```
---
<div align="center">
Feito por Raphael da Silva 🚀 <br/>

</div>