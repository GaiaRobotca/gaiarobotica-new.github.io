# Evolução 2027 — Blog e loja da GAIA

## Origem e limites

- Fork pessoal de desenvolvimento: Pedronsjaja/gaiarobotica-new.github.io, base `552755fdecd0dd1b049e4c7fd683e01fcc895caf`.
- A atualização incorpora os arquivos públicos do original GaiaRobotca/gaiarobotica-new.github.io em `15f98e14b3448955305dc15c9f29dd213b4abdbb`, após comparar a árvore. Preserva a apresentação pessoal do README, os créditos e a autoria existentes; atualiza a documentação da loja para seu comportamento real. Inclui identidade institucional, artigo de construção civil, parceiros e correção do cadastro de ex-membros.
- Portal de referência: [ciclos anuais e calendário](https://github.com/GaiaRobotca/portal-gaia/commit/781d84aa69cab2bf91ac5daa93f426226a3389dc), [presença e Excel](https://github.com/GaiaRobotca/portal-gaia/commit/a12004800cb594beded0f3b16ed1f9230926cb72), [ex-membros](https://github.com/GaiaRobotca/portal-gaia/commit/3238411aff76981d7ec63f9e3a3e233e87bfa0ea). A agenda replica somente os 44 eventos acadêmicos públicos versionados; não usa dados internos, login, configurações Firebase ou credenciais. Data da consulta original: 25/12/2026; confirmar eventuais retificações com a UFTM.

## Alterações

- Agenda pública estática, gerada de `data/agenda.json`: períodos, busca, filtro de semestre, filtro de prazos e estados de lista vazia. Datas locais calculadas no fuso de São Paulo; intervalos inclusivos. Funciona sem JavaScript para consulta de todo o ano.
- Navegação e rodapé gerados incluem Agenda e acesso ao portal interno (link). Link da agenda na home e no portal de links. Sem sincronização privada automática.
- Aprenda: corrige total exibido para dez guias. Os artigos e suas fontes foram preservados.
- Maria Cecília está somente nos ex-integrantes; nome e foto preservados. Nenhuma operação no banco de dados do portal.
- Loja: grade finita de três produtos, busca, categoria, estado vazio, detalhes sem depender de hover, limite de quantidade, recuperação de sacola inválida, manutenção dos fluxos de orçamento por e-mail e dos dois temas. Separação de catálogo e testes unitários.

## Próximas fases, não realizadas

1. **Crítico:** loja independente GaiaRobotca/loja-gaia e a loja estática ainda são sistemas distintos. Definir uma fonte canônica, manter URLs antigas, homologar Firebase Auth/Firestore/Storage em ambiente isolado. O painel legado e as permissões em produção permanecem não verificados. Não conectar o frontend público a dados privados do portal.
2. **Alto:** validar preços, fotos reais, variantes, dimensões, material, composição de kits, estoque e política de retirada/entrega com a equipe. Não inventar estes dados. Em eventual integração do carrinho dinâmico, revalidar preço e estoque no servidor; não limpar a sacola ao meramente abrir o WhatsApp.
3. **Alto:** utilizar os ciclos anuais e exportações do portal como inspiração para relatórios públicos de impacto exclusivamente agregados e revisados pela coordenação. Não publicar horas individuais, presenças, certificados, e-mails, rankings ou listas internas.
4. **Médio:** trilhas editoriais Arduino, ROS 2, CAD, impressão 3D e controle, apenas com material real e revisado; consolidar portfólio técnico, oportunidades de parceria e agenda de eventos públicos autorizados.
5. **Médio:** medir Lighthouse e Core Web Vitals em produção e realizar testes em Firefox, Safari, dispositivos físicos e tecnologias assistivas.

## Validação desta etapa

- `python scripts/validate_site.py`: 48 HTML, 1502 referências, 0 erros.
- `python scripts/sync_site.py`: 26 páginas; conferir idempotência com diff.
- `node --test tests/*.test.cjs`: 4 testes de catálogo/sacola aprovados.
- `python -m unittest discover -s tests -p 'test*.py'`: 4 testes de agenda/cadastro aprovados.
- `find assets/js loja/js -name '*.js' -print0 | xargs -0 -n1 node --check`: sem erros.
- `python scripts/check_2027.py`: roteiro de regressão Chromium preparado. **NÃO EXECUTADO COM SUCESSO**: binário Chromium ausente neste ambiente; download pelo Playwright recebeu HTTP 403. Executar em CI ou ambiente com Chromium instalado. Revisão visual e desempenho: NÃO MEDIDOS.

Nenhum dado de produção alterado, nenhuma mensagem ou pedido enviado, nenhuma regra Firebase implantada. O trabalho deve permanecer numa branch de revisão até homologação.
