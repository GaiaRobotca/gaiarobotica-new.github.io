# Loja GAIA

Vitrine estática com catálogo de chaveiros personalizados, adesivos e kit de carrinho Arduino.

- Catálogo público único **desta vitrine**: `js/catalog.js`. IDs estáveis, busca sem distinção de acentos e filtros.
- Cada produto aparece uma única vez; a grade não repete produtos ao rolar.
- Detalhes acessíveis por clique, toque e teclado; temas claro/escuro, sacola persistente e quantidade limitada a 99 unidades por item (limite da interface, não estoque).
- Preços, disponibilidade e condições de produção permanecem sob consulta. As imagens são referências, não fotos confirmadas de itens à venda.
- Pedido, personalização e sugestão geram rascunhos de e-mail para o canal já configurado. O visitante confirma o envio; a sacola é preservada. Nenhum pagamento, reserva de estoque, envio automático ou gravação de dados pessoais no servidor.
- O site não carrega o Firebase nem o painel antigo. Não conecte a vitrine ao catálogo legado sem homologação das permissões, identificação de administradores e definição da fonte única de produtos.

## Testar

A partir da raiz do blog:

```sh
node --test tests/catalog.test.cjs
python scripts/validate_site.py
python -m pip install playwright
python -m playwright install chromium
python scripts/check_2027.py
```

O teste de navegador usa servidor local, bloqueia chamadas externas e intercepta o acionamento do aplicativo de e-mail. Nenhum pedido é enviado.
