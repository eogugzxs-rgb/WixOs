# WixOs 1.0 Alpha — geração da ISO

Este repositório contém o projeto existente e um workflow para tentar gerar a ISO completa em GitHub Actions, em vez de instalar uma VM no seu computador. A compilação ainda não foi executada ou validada; não há ISO dentro deste ZIP.

1. Extraia o ZIP. Crie um repositório no GitHub com README inicial.
2. Envie todo o conteúdo desta pasta ao repositório, inclusive `.github` (use Git se o envio pelo navegador omitir arquivos ocultos). Não envie apenas o ZIP. Confirme que `.github/workflows/build-iso.yml` aparece no repositório.
3. Na aba Actions, selecione **Gerar ISO WixOs** e clique **Run workflow**. Se Actions estiver desativado, habilite-o. Verifique a política e os limites de uso da sua conta antes de executar. Repositórios privados podem consumir minutos e armazenamento do plano.
4. Se o job concluir com sucesso, abra a execução e, em Artifacts, baixe **WixOs-1.0-alpha-amd64**. Extraia o ZIP de artefato: contém a ISO e SHA256SUMS. Caso falhe, leia o artefato log-wixos ou os logs na página da execução.
5. Teste a ISO em VM antes de gravar no pendrive e instalar. O projeto é Alpha: boot, interface, drivers e instalador ainda não foram testados.

A execução usa um container Debian 13 privilegiado dentro de uma VM descartável do GitHub, necessário para operações de montagem do live-build. Não execute este workflow em um executor próprio que contenha dados importantes. A limpeza de espaço atua somente no executor hospedado. Não há implantação automática, cobrança autorizada pelo projeto, ou envio de informações pessoais. A disponibilidade de espaço, os limites de artefato e as cotas do GitHub podem impedir a conclusão. O projeto não implementa a refração Liquid Glass real.

Veja LEIA-ME.txt para compilação local alternativa e detalhes técnicos.
