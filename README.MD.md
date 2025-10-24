# Image Resizer Lambda

## Descrição

O **Image Resizer Lambda** é uma aplicação que automatiza o redimensionamento de imagens carregadas em um bucket S3. Toda vez que uma imagem é adicionada à pasta `uploads/`, a função Lambda é acionada, redimensiona a imagem e salva o resultado na pasta `resized/` do mesmo bucket.

Essa aplicação é útil para automatizar o processamento de imagens em sistemas que exigem diferentes tamanhos, sem precisar de intervenção manual.

---

## Arquitetura

- **Bucket S3:** `image-resizer-bucket-marcelo-2025`  
  - Pasta `uploads/`: onde você envia as imagens originais.  
  - Pasta `resized/`: onde a Lambda salva as imagens redimensionadas.

- **Lambda Function:** `image-resizer-lambda`  
  - Linguagem: Python 3.10  
  - Trigger: acionada por eventos de criação de objeto no S3 (`s3:ObjectCreated:*`) dentro da pasta `uploads/`.  
  - Permissões: leitura e escrita no bucket S3 e criação de logs no CloudWatch.  

- **IAM Role:** `image-resizer-lambda-role`  
  - Permite que a Lambda acesse o bucket e grave logs.

---

## Como funciona

1. Um arquivo de imagem (ex: `foto.jpg`) é enviado para `uploads/` no bucket S3.  
2. O S3 dispara a função Lambda automaticamente.  
3. A Lambda redimensiona a imagem (definido no código Python).  
4. A imagem redimensionada é salva na pasta `resized/`.  
5. Logs de execução são registrados no CloudWatch para monitoramento.

---

## Testando a aplicação

1. Acesse o **AWS S3 Console**.  
2. Abra o bucket `image-resizer-bucket-marcelo-2025`.  
3. Navegue para a pasta `uploads/` (crie se necessário).  
4. Faça o upload de uma imagem `.jpg`.  
5. Aguarde alguns segundos e verifique a pasta `resized/` para ver a imagem processada.  
6. Confira os logs no **CloudWatch → Log groups → /aws/lambda/image-resizer-lambda** para detalhes da execução.

---

## Observações

- O bucket S3 e a Lambda estão configurados para funcionar juntos de forma automática.  
- Certifique-se de que as permissões do usuário AWS permitem criar, ler e deletar políticas e funções Lambda, além de acessar o bucket.  
- Você pode ajustar o tamanho da imagem no código Python da Lambda.

---

## Estrutura do projeto

```
.
├── lambda_function.zip   # Código da Lambda
├── main.tf               # Terraform para criar recursos
├── README.md             # Este arquivo
└── variables.tf          # Variáveis Terraform
```

---

Feito para ser **simples, automático e escalável**, garantindo que todas as imagens enviadas para o bucket sejam processadas sem intervenção manual.