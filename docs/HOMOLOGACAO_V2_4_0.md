# Homologação — DF-e Data Explorer V2.4.0-rc.1

Esta é a candidata à versão estável, não uma certificação fiscal. A versão técnica só deve ser promovida para `2.4.0` após homologação, sem substituir catálogos por dados mais antigos.

## 1. Antes de publicar

- [ ] Conferir a base do repositório e preservar alterações posteriores nos catálogos, snapshots e pacotes XSD. O incremental foi produzido sobre V2.3.53-beta.1.
- [ ] Fazer backup ou criar uma tag do commit em produção; trabalhar em branch de revisão. Não usar push forçado.
- [ ] Aplicar os arquivos incrementais com a estrutura original, inclusive `.github/workflows/`. Se o monitor atualizou dados simultaneamente, preservar os dados novos e regenerar os arquivos derivados com `python scripts/prepare_release.py`.
- [ ] Instalar dependências com `pip install -r requirements.txt pytest` e executar `python scripts/prepare_release.py`. Depois executar `python scripts/release_gate.py` (somente leitura). Um erro impede a liberação técnica; corrigir a origem em vez de desabilitar o teste.
- [ ] No GitHub Actions, executar **Validar código e seleção** e conferir ambos os jobs: testes e browser. Os testes de navegador requerem Chromium e as dependências Playwright/PyMuPDF.
- [ ] Aguardar a aprovação dos testes antes de publicar a branch main. Em Settings → Pages, preferir GitHub Actions, para permitir a comprovação de publicação. O modo branch é preservado, mas não executa a verificação personalizada de deploy.

## 2. Em produção

- [ ] Executar **Publicar Explorador no GitHub Pages** e confirmar os logs de verificação do comprovante por versão, commit e SHA-256. O workflow atual tem uma validação crítica própria antes do deploy; o job completo de navegador é separado, em `validar.yml`.
- [ ] Abrir o endereço público do projeto, recarregar a página e conferir V2.4.0-rc.1 no cabeçalho.
- [ ] No Diagrama XML, conferir início recolhido; expandir ICMS, marcar apenas alguns campos, recolher, passar ao Leiaute do MOC e à Impressão e voltar; seleção não deve mudar por expansão, filtros ou navegação.
- [ ] Repetir com IBS/CBS, NCM/CFOP, emitente, campos homônimos em ramos distintos e outro DF-e. Conferir que nenhuma seleção de um documento vaza para outro.
- [ ] Gerar PDF tabular, diagramático e integrado; verificar seleção estrita, leitura dos nomes, orientação A4/A3, continuação, página e ausência de cortes. Testar impressora física, se utilizada.
- [ ] Testar no computador e em celular físico; verificar toque, rolagem, zoom, tela cheia e desempenho real.
- [ ] Abrir HTML offline; conferir versão, seleção e catálogos. A cópia offline não verifica fontes oficiais.
- [ ] Na Central de Atualizações, conferir saúde MOC/XSD, última tentativa/sucesso, alertas, comprovante e diagnóstico. Não interpretar 'comparação executada' como vigência comprovada.

## 3. Pendências para promoção definitiva

- [ ] Verificar a execução real do monitoramento agendado e o comportamento de falhas na infraestrutura.
- [ ] Conferir cobertura e vigência dos pacotes XSD nas fontes oficiais: a base recebida registra as dez famílias com cobertura parcial.
- [ ] Revisar os vínculos e cardinalidades pendentes da auditoria NF-e/NFC-e com evidência documental, sem inferência por similaridade de nome. A última auditoria armazenada registra 1.103 elegíveis, 1.003 correspondências únicas e 100 pendências estruturais/variantes. Não alterar catálogos automaticamente.
- [ ] Confirmar se o servidor opcional Render é necessário; a consolidação de seu fluxo legado e uma auditoria independente de segurança continuam pendentes.
- [ ] Registrar commit publicado, data e responsável pela homologação, evidências dos testes e pendências aceitas explicitamente. Só então promover a versão; a eventual estabilidade do software deve permanecer distinta da validação fiscal.

## 4. Reversão

Se ocorrer regressão, interromper a promoção e restaurar a versão de código aprovada mediante revisão do commit. Preservar dados fiscais posteriores; regenerar os artefatos a partir dos catálogos compatíveis e repetir a validação/publicação. Não usar o ZIP completo antigo para sobrescrever dados mais recentes. Em caso de falha na coleta oficial, conservar a última base disponível e comunicar o estado de falha/antiguidade.
