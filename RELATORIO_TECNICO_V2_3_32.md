# DF-e DATA EXPLORER — V2.3.32-beta.1

## Escopo
Ajuste visual pontual solicitado pelo usuário para remover o botão **"Recolher menu"** da interface do Diagrama XML, preservando o restante do fluxo simplificado implementado na V2.3.31.

## Implementação
- Removido o botão `#diagramSidebar` de `public/index.html`.
- Removido o mesmo botão da versão offline `public/EXPLORADOR_OFFLINE_COMPLETO.html`.
- Ajustado `public/app.js` para tratar o botão como opcional, evitando erro de JavaScript quando o elemento não existe.
- Atualizada a versão interna do aplicativo para `2.3.32` em HTML, scripts de PDF e cabeçalhos.
- Atualizado `CHANGELOG.md`, `VERSION` e `README.md`.

## Arquivos alterados
1. `public/index.html`
2. `public/app.js`
3. `public/pdf-export.js`
4. `public/styles.css`
5. `public/EXPLORADOR_OFFLINE_COMPLETO.html`
6. `CHANGELOG.md`
7. `VERSION`
8. `README.md`
9. `RELATORIO_TECNICO_V2_3_32.md`

## Validação realizada
- Conferência textual para garantir que o botão não aparece mais em `public/index.html` e `public/EXPLORADOR_OFFLINE_COMPLETO.html`.
- Conferência do JavaScript para garantir que a ausência do botão não gera falha.
- Não foi necessária alteração na lógica de seleção, impressão ou sincronização do Diagrama XML com o MOC.

## Limitações e observações
- Esta atualização foi validada por inspeção local e verificação textual, sem nova rodada completa da suíte histórica de testes.
- A funcionalidade de recolher a barra lateral continua existente apenas no código como comportamento opcional, mas sem gatilho visível na interface.
- Decisão assumida sem nova confirmação: remover apenas o botão solicitado, preservando os demais controles legados existentes no mesmo bloco.
