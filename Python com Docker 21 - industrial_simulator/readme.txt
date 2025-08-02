Simulador de Produção Industrial com Controle de Estoque
========================================================

Este projeto simula uma pequena linha de produção com controle de insumos e produtos,
incluindo interface visual, alertas de estoque baixo e relatórios.

Como executar com Docker
------------------------

1. Certifique-se de ter o Docker instalado:

   Windows/macOS:
     - Instale o Docker Desktop: https://www.docker.com/products/docker-desktop
     - Após instalar, certifique-se de que está rodando.

   Linux (Debian/Ubuntu):
     sudo apt update
     sudo apt install docker.io
     sudo systemctl start docker
     sudo systemctl enable docker

2. Clone ou baixe o projeto:
     git clone <url-do-repo>  (ou copie os arquivos)

3. No terminal, dentro da pasta do projeto, execute:

   docker build -t simulador-producao .

4. Depois de construir a imagem, execute o container:

   docker run -p 8050:8050 simulador-producao

5. Acesse no navegador:
   http://localhost:8050

Relatórios e Interface
----------------------

- Interface com visualização de estoque e alertas.
- Pode ser expandido para permitir cadastro de produtos e etapas.
