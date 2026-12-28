# Homologação 2027

A candidata oficial tem base em `15f98e1`. A revisão do fork pessoal veio do merge do PR #1 em `533513e29cca558e0d06503b825accc22c4d630f`. Aplicou-se o diff funcional entre as duas árvores e preservaram-se o README institucional, os registros de equipe, as fotos originais e o conteúdo histórico. Maria Cecília continua na página de ex-membros; não há transferência de horas ou dados privados para o blog.

- `check_2027.py`: agenda com 44 eventos, filtros, busca, estados vazios, ex-membros, dez guias, sacola, quantidades, detalhes, rascunho de orçamento e persistência de tema.
- `check_browser.py`: Chrome instalado no Windows, servidor local e rede externa bloqueada. 111 verificações, zero falhas, incluindo 26 páginas em 320, 390, 768 e 1440 px. Corrigidas rolagens laterais em Aprenda, Contato, Todos os links, notícia SAE Brasil e conquista Escolas.
- `check_brand.py`: 28 combinações de página/tema e 112 verificações de largura. Zero violações automáticas axe nos critérios selecionados, zero transbordamentos e respostas HTTP locais com erro.
- `validate_site.py`: 48 HTML, 1502 referências locais, zero erros. Regressões de catálogo e agenda aprovadas, assim como sintaxe JS e geração dos arquivos.
- Lighthouse em servidor local, em desktop e perfil móvel simulado. Em Aprenda foi mantida a imagem original e criada uma cópia WebP para o card, de 243990 para 50256 bytes. As pontuações são amostras de laboratório, não métricas de usuários reais.
- Revisão visual em desktop e mobile da agenda, blog, Aprenda, equipe, ex-membros e loja. Testes de formulários usaram mensagens fictícias e não abriram o cliente de e-mail. Nenhum pedido foi enviado.

A agenda mantém as datas da revisão já aprovada, provenientes do Anexo I de Uberaba consultado em 25/12/2026. Retificações futuras são atualização editorial independente.
`index.html` e `paginas/patrocine.html`: o antigo link da empresa no LinkedIn retornou 404. Substituído pelo destino anunciado no [Linktree oficial da GAIA](https://linktr.ee/gaiarobotica). O destino direto do LinkedIn restringe a verificação automatizada; outras referências com 403 foram mantidas, pois o bloqueio não confirma URL quebrada.
