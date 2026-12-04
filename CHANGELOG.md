## V2.4.2 — 04/12/2026
- Auditoria MDF-e e quatro modais, evidências XSD e recuperação contextual de prestação parcial.
- Mantém seleção, impressão e documentos anteriores; revisão v1.04 pendente.

## V2.4.1 — 04/12/2026
- Auditoria CT-e modelo 57 por seção XSD, com evidências, correções de projeção e diagnóstico de pendências.
- Mantém catálogos e pacotes fiscais originais, impressão e seleção integradas.

## V2.4.0-rc.5 — 03/12/2026
- Nova impressão da visão atual: respeita expansão, referências não selecionadas e seleção visível; não altera a seleção global.
- Mantém os modelos anteriores e usa paginação compacta quando a visão não cabe com legibilidade.

## V2.4.0-rc.4 — 03/12/2026

- Modelo compacto vetorial por ramos, com caixas menores, continuidade e aproveitamento horizontal de componentes independentes.
- Nova opção padrão de diagrama para papel; formatos anteriores mantidos.
- Mapa redundante dispensado quando o mesmo diagrama compacto já integra o relatório combinado.
- Testes de regressão da seleção, geometria, paginação e PDF.

## V2.4.0-rc.3 — 03/12/2026

- Adicionada opção Árvore XML — Fiel ao diagrama da tela, inclusive no mapa opcional do MOC.
- Reutilização do motor de layout e dados visuais da tela, com caixas e conectores vetoriais, sem controles interativos.
- Paginação por fragmentos com referências de continuidade e cobertura estrita dos registros selecionados.
- Regressões e teste real de PDF adicionados ao workflow.
- Mantidos modelos anteriores, catálogos, XSD e funcionalidades da RC2.

## V2.4.0-rc.2 — 03/12/2026

- Corrigida a divergência entre registro CT-e/CT-e OS, HTML offline e manifesto de saúde após atualização dos dados.
- Cache e PDF distinguem a versão candidata completa.
- Monitoramento sinaliza cobertura XSD parcial após preservar/publicar os dados.
- Render reconstrói e valida os artefatos no build.
- Catálogos e evidências fiscais preservados.

## V2.4.0-rc.1 — 03/12/2026

- Consolidação da identificação de versão e dos artefatos online/offline.
- Verificação de consistência da liberação e regressão crítica antes da publicação por Actions.
- Checklist de homologação e regressões Chromium na validação.
- Candidata à estabilidade; dados fiscais preservados e pendências externas explícitas.

## V2.3.53-beta.1 — 02/12/2026

- Reutilização do grafo hierárquico, índices por grupo, pesquisa e cache de auditorias por catálogo.
- Validação de importações JSON e exportação CSV defensiva; presets isolados.
- Servidor opcional: atualização administrativa serializada, cabeçalhos defensivos e bloqueio de listagem de diretórios e links simbólicos externos.
- Monitor XSD: URLs malformadas não interrompem a leitura de publicações válidas.
- Testes de segurança, regressão e compatibilidade com os 14 catálogos. Nenhuma regra fiscal alterada.

## V2.3.52-beta.1 — 02/12/2026

- Manifesto determinístico de saúde e sincronização do MOC, XSD e auditoria NF-e/NFC-e.
- Painel recolhido inicialmente, evidências SHA-256, indicação de antiguidade e bloqueio de diagnósticos incompatíveis.
- Correção de métricas da rodada XSD em caso de falha e descarte de links inválidos sem inferir tokens.
- Integração com workflows, comprovante Pages e versão offline.
- Preservação integral dos 160 arquivos de dados recebidos.

## V2.3.51-beta.1 — 02/12/2026
- Revisão do pai físico, marcadores documentais e namespaces.
- Envelope por ocorrência do pai, distinguindo cardinalidade local e alternativas.
- Filtros e exportação CSV; nenhuma alteração fiscal automática.

## V2.3.50-beta.1 — 02/12/2026
- Triagem rastreável de ambiguidades, vínculos, divergências, cardinalidades e vigências.
- Filtro, paginação e CSV da fila e dos caminhos XSD sem correspondência única.
- Catálogos e regras fiscais preservados; auditoria estrutural, não certificação.

## V2.3.49-beta.1 — 02/12/2026
- Diagrama horizontal: cada registro primário uma vez, referências ao pai direto marcado, aviso de fonte pequena e agrupamento de fragmentos curtos.
- MOC: orçamento físico de colunas conforme conteúdo e profundidade, reserva para descrições e aviso de tags reduzidas.
- Seleção estrita e dados fiscais preservados.

## V2.3.48-beta.1 — 02/12/2026
- Paginação vertical e compacta: altura individual das caixas, título em uma linha, referência apenas de pais selecionados, contagem de registros primários e continuação por fragmento.
- Aproveitamento do papel com agrupamento de fragmentos quando HTML e PDF vetorial cabem na mesma página; reserva para o cabeçalho inicial e aviso de fonte pequena.
- Navegação na prévia por página sem mudar a seleção; preservados MOC, XSD, impressão estrita e dados.

## V2.3.47-beta.1 — 02/12/2026
- Controles compactos de zoom, ajuste e centralização fora das opções avançadas; disponíveis em tela cheia.
- Zoom ancorado, sem reconstrução SVG; pesquisa paginada com correspondências exatas priorizadas; arraste seguro.
- Formato de impressão selecionável e conectores ortogonais no diagrama horizontal, preservando paginação e seleção estrita.

## V2.3.46-beta.1 — 01/12/2026
- Motor de geometria horizontal/vertical iterativo com conectores ortogonais e níveis relativos ao ramo visível.
- Caixas compactas, referências de navegação tracejadas, expansão por teclado e preservação da posição do nó ao abrir/recolher.
- Seleção, MOC, impressão estrita e auditor XSD preservados. Testes de geometria nos 14 catálogos e regressões.

## V2.3.45.2-beta.1 — 01/12/2026
- Suporte a inclusão XSD sem targetNamespace e contextos efetivos de namespace distintos; resolução de referências e tipos compartilhados.
- Comparação executada com pacote monitorado PL_010h_v1.03; evidências de tipo, arquivo e linha.
- Testes de regressão sintéticos e pacote real quando disponível. Nenhuma alteração fiscal automática.

## V2.3.45.1-beta.1 — 01/12/2026
- Sincronização completa antes da validação CI.
- Testes históricos em snapshot preservado; testes dinâmicos do catálogo corrente.
- Monitor rejeita push concorrente sem rebase; auditoria independente sincroniza HTML offline; validação explicitamente solicitada após atualizações automáticas.
- Catálogos e pacotes XSD preservados; correção do auditor XSD reservada à V2.3.45.2.

## V2.3.45-beta.1 — 01/12/2026
- Auditoria documental consolidada da NF-e/NFC-e, dez verificações de integridade interna e relatório por registro (JSON/CSV).
- Fase 1 encerrada no roteiro de implementação, sem certificar conformidade fiscal; XSD 010h, W06d.1, variantes e vínculos permanecem na fila de revisão.
- Comando de auditoria e artefato da CI, preservação integral da seleção e do espaçamento aprovado na V2.3.44.1.

## V2.3.44.1-beta.1 — 01/12/2026
- Correção visual pontual: largura da coluna Campo baseada nos nomes e profundidade, recuos compactos, trilhos mais finos, nomes sem divisão de caracteres em tela, prévia e PDF vetorial.
- Seleção, relações e catálogos preservados. V2.3.45 permanece reservada à auditoria final.

## V2.3.44-beta.1 — 01/12/2026
- Classificação documental de ciclo de vida e comparação auditável entre snapshots, com hashes, pesquisa, filtros e exportação JSON.
- Rastreia W06d.1 nos dois snapshots e registra datas documentais da regra sem inferir vigência fiscal.
- Mantém seleção estrita, históricos, catálogos e hierarquia. XSD oficial e vigências efetivas pendentes.

## V2.3.43-beta.1 — 01/12/2026
- Auditoria documental dos grupos tributários NF-e/NFC-e por contexto hierárquico, com pesquisa, filtros, modalidades e exportação JSON.
- Referências item × totalizador com escopo e fonte; alerta de ausência de W06d.1 no catálogo local comparado ao MOC online.
- Mantém seleção estrita, catálogos e hierarquia; certificação XSD e regras fiscais completas pendentes.

## V2.3.42-beta.1 — 01/12/2026
- Consulta de cardinalidades documentais e alternativas CG/CE, independente da seleção.
- Identificação de contexto opcional, repetitivo e alternativo; evidências de compositores no auditor XSD.
- Preserva impressão estrita; famílias e cardinalidades efetivas pendentes de XSD oficial.

## V2.3.41-beta.1 — 01/12/2026
- Projeção XML indicativa independente da árvore documental MOC, sem transformar sequências e controles em tags.
- Consulta comparativa, ficha técnica, colunas opcionais no dicionário e exportação JSON; seleção estrita e grafo documental preservados.

## V2.3.40-beta.1 — 01/12/2026
- Recuperação documental condicionada VA01–VA04, com fonte oficial anterior e aviso de XSD pendente. Caminho documental separado do XPath.
- Um ramo órfão reintegrado documentalmente; não certifica a hierarquia física.

## V2.3.39-beta.1 — 01/12/2026
- Auditoria individual de todos os registros da projeção saneada, inclusive na ausência do pacote.
- Indicadores de cobertura com denominadores explícitos, evidências de candidatos e manifesto SHA-256 dos XSD usados.
- Exportação CSV na Central de Atualizações e manutenção do JSON.
- Reutilização segura de cookies normais na coleta XSD.
- Validação real pendente: ZIP oficial 010h v.1.03 indisponível no ambiente.

## V2.3.38-beta.1 — 01/12/2026
- Saneamento documental NF-e: histórico separado, variantes monofásicas identificadas e ramos órfãos sinalizados.
- Importador preserva marcação de exclusão; auditoria não confirma vigência por coincidência de XPath.
- Seleção e impressão estritas da V2.3.37.1 preservadas.

## V2.3.37.1-beta.1 — 01/12/2026
- Hotfix: MOC selecionado, prévia, mapa opcional e PDF usam exclusivamente os registros marcados.
- Ancestrais continuam disponíveis no grafo e como referência mínima de navegação no diagrama, sem registros extras no relatório.
- Mantidos níveis reais, expansão, seleção, fontes fiscais e roteiro a partir da V2.3.38.

## V2.3.37-beta.1 — 01/12/2026
- Etapas Diagrama XML, Leiaute do MOC e Impressão agora são botões de navegação acessíveis.
- Projeção da seleção no MOC sem expansão automática; acesso à impressão inclusive sem seleção, com orientação.
- Preservação da seleção, grafo, documento e opções de impressão durante a navegação.
- Explorador hierárquico: o ponto dos campos sem filhos deixou de ser botão de expansão.

## V2.3.36-beta.1 — 30/11/2026
- Níveis hierárquicos compactos N0, N1, N2… nas visualizações e impressão.
- Mantidos os alertas de sequência documental, contexto e vínculo pendente; auditor XSD V2.3.35 inalterado.

## V2.3.35-beta.1 — 30/11/2026
- Integração da auditoria V2.3.34 sobre o snapshot atualizado enviado pelo usuário.
- Fila de revisão dos vínculos pendentes com evidência de arquivo e linha do XSD quando disponível.
- Ação independente Auditar XSD NF-e: importação manual do ZIP e diagnóstico sem recolher todos os manuais.
- Diagnóstico do monitor e bloqueio de referência MOC incompatível.

## V2.3.34-beta.1 — 30/11/2026
- Auditoria MOC × XSD NF-e 4.00, sem modificar vínculos automaticamente.
- Relatório por caminho, namespace, declaração e cardinalidade local; integração à rotina de monitoramento.
- Pacote oficial ainda indisponível na base local; sem certificação XSD.

## V2.3.33-beta.1 — 30/11/2026
- Resolução contextual de IDs repetidos da NF-e por chave única do pai; grafo compartilhado na seleção, diagrama, árvore, MOC e impressão.
- Recuperação pontual de 22 linhas do MOC NT 2026.008 v.1.01 e exclusão de quatro duplicações na projeção; catálogos brutos preservados.
- Importador aceita numeração alfanumérica e múltiplos pontos, mantém chaves anteriores e exclui exemplo de cobrança após assinatura.
- Sequências e regras de controle não recebem XPath. Vínculos incertos sinalizados, sem certificar XSD.
- Testes de hierarquia, importação e auditoria no GitHub Actions.

## V2.3.32-beta.1 — 30/11/2026
- Removido o botão "Recolher menu" da área de controles legados do Diagrama XML.
- Ajustado o JavaScript para funcionar normalmente mesmo sem esse botão na interface.
- Atualizada a versão interna dos arquivos principais e do HTML offline para evitar divergência de cache e PDF.

## V2.3.31-beta.1 — 30/11/2026

- Fluxo inicial Diagrama XML → Leiaute MOC → Impressão, com menus avançados recolhidos.
- Pesquisa sob demanda e comandos duplicados de impressão fora da área principal.
- Central de impressão simplificada, layout móvel compacto e regressão do fluxo integrado.
- Hotfix Pages, catálogos e monitoramentos preservados.

## V2.3.30-beta.1 — Hotfix de publicação 01 (30/11/2026)

- Evita conflito entre publicação por branch e GitHub Actions; mantém verificação de integridade no modo workflow.
- Diagnóstico HTTP inclui o caminho do arquivo ausente.

## V2.3.30-beta.1 — 30/11/2026

- Estado de expansão compartilhado; expansão independente da seleção.
- Projeção XML integrada no MOC, pesquisa com seleção explícita e impressão MOC/Diagrama/Ambos.
- Catálogos e monitoramento preservados.

## V2.3.29-beta.1 — relacionamentos hierárquicos

- Recupera vínculos entre tabelas do mesmo escopo e o caso documentado de pgto (Ele.=E, Tipo=G).
- Preserva IDs, dados originais, seções legítimas e alertas sem evidência.
- Não certifica XSD nem altera os catálogos e seus históricos.

## V2.3.28-beta.1 — monitoramento independente de XSD

- Consulta fontes de publicação de dez famílias (14 catálogos/variantes).
- Registra publicações, downloads reconhecidos, diferenças estruturais e snapshots anteriores.
- Protege referências anteriores de perdas suspeitas e sinaliza limitações de cobertura.
- Inclui status e eventos na Central de Atualizações, HTML offline e comprovante de publicação.
- Mantém o leiaute, seleção e impressão anteriores. Primeira coleta real pendente de validação.

## V2.3.27-beta.1 — grupos recolhidos

- Todos os grupos editoriais e subgrupos XML do Leiaute MOC começam recolhidos em cada catálogo.
- Recolher tudo fecha grupos e subgrupos, preservando a seleção para impressão.
- A seleção de um filtro ou uma pesquisa abre os grupos correspondentes sem selecionar registros.
- Dados, monitoramento, hierarquia visual e impressão preservados.

## V2.3.26-beta.1 — comprovação da publicação

- Reconstroi os artefatos com os catálogos do checkout de publicação, antes de enviar ao Pages.
- Gera comprovante de versão, commit, horário de preparação e SHA-256 de 23 arquivos (14 catálogos, monitoramento e recursos do aplicativo).
- Após deploy, verifica os bytes do endereço público /public/; falha explicitamente se o site divergir após novas tentativas.
- Central de Atualizações diferencia a coleta do comprovante do pacote publicado e confere a integridade do monitoramento recebido; cópia offline e modo branch não alegam confirmação.
- Agendamento e catálogos preservados; nenhuma alteração nas regras fiscais, na hierarquia ou na paginação.

## V2.3.25-beta.1 — monitoramento multidocumento

- Verificação diária única às 11:17 UTC (07:17 em Rondônia), cobrindo 14 catálogos em 10 fontes.
- Comparação de inclusões, alterações, exclusões propostas, grupos e referência do manual; snapshots e histórico por documento.
- Proteção contra extração incompleta e aumento de inconsistências hierárquicas; falha isolada por documento.
- Central de atualizações com última verificação/sucesso, diferenças, CSV e avisos lidos localmente; relatório offline incluído.
- Solicitação explícita de publicação do Pages após commit, inclusive diagnóstico de falhas; e-mail SMTP opcional após commit.
- Preservação integral dos catálogos e da interface de leiaute/impressão; 42 testes Python, quatro suítes JS e regressão em Chromium.
- Execução real do agendamento e publicação dependem de ativação no GitHub; não inclui monitoramento de XSD/NT em fontes externas.

## V2.3.24-beta.1 — inicialização e consistência da publicação

- Catálogo NF-e real embutido na página inicial, sem dependência de requisição para sair da demonstração.
- Recursos auxiliares inválidos não interrompem a coleta dos demais; Pages consulta caminhos estáticos.
- Verificação de versão e reconstrução de artefatos antes da publicação; testes de regressão de navegação e PDF.
- Sem alterações nos catálogos, hierarquia, seleção ou estilos aprovados.

## V2.3.23-beta.1 — paridade dos leiautes multidocumento

- Aplicados os mesmos comandos de expansão e seleção da NF-e a todos os documentos.
- Rótulos de grupos mais claros; atributos isolados reunidos à seção do pai quando comprovado.
- Reconhecimento de GS/SG e Raiz; recuperação conservadora de 34 vínculos na visualização, demais avisos explícitos.
- Coluna Pai ampliada nos relatórios sem ID oficial; preservado o PDF NF-e.
- Catálogos originais, chaves, importadores e workflows preservados; 19 PDFs reais de QA.

## V2.3.22-beta.1 — correção da instalação e publicação dos importadores

- Workflows executáveis diretamente em `.github/workflows/`; preservadas cópias históricas inertes.
- GitHub Pages preserva o endereço `/public/`; diagnóstico de coleta na tela de catálogo indisponível.
- Alternativa de importação Windows e instrução para criação correta do workflow.
- HTML offline inclui a base NF-e publicada; correção de título de catálogo.
- Coleta remota de novos manuais e validação XSD ainda pendentes; sem catálogos fictícios.

# V2.3.21-beta.1 — 2026-11-27 (entrega parcial)

- Carregador multidocumento baseado nos catálogos presentes, com variantes CT-e e BP-e e seleção isolada.
- Importador comum de tabelas Leiaute por Pai/ID ou Nível, com rastreabilidade, validação estrutural, diagnóstico e preservação de dados anteriores em falhas detectadas.
- Workflows na pasta correta, publicação preservando o endereço /public/ e reconstrução da versão offline.
- A tentativa de coleta real falhou por DNS; nenhum catálogo novo foi confirmado. NF-e/NFC-e e DC-e piloto preservados. Testes de novos documentos usam fixtures, não dados fiscais reais.

# V2.3.20-beta.1 — 2026-11-26

- Primeira etapa multidocumento: registro único dos dez itens do portal e dois catálogos navegáveis (NF-e/NFC-e e piloto DC-e).
- Separação de seleção, contexto, filtros e conjuntos salvos; oito documentos pendentes não exibem dados de NF-e.
- DC-e: 111 registros estruturais, importador HTML independente com validação e workflow manual; descrições, observações e XSD ainda pendentes.
- Consultas técnicas contextuais; motor e layout de impressão compartilhados. Caso de regressão NF-e W22 preservado em A4 retrato.

# V2.3.19-beta.1 — 2026-11-26

- Corrige quebra antecipada no fluxo HTML, elimina agrupamento artificial de linhas e limita folga de compatibilidade entre motores.
- Preserva fonte da tabela, redistribui largura no A4 retrato e abre o mesmo PDF vetorial para imprimir ou baixar.
- Validação de versão do HTML e gerador PDF, assets versionados e offline sincronizado.
- Caso real de 22 registros: uma página A4 retrato, 8,5 pt, sem redução da fonte.

# V2.3.18-beta.1 — ajuste de página e paginação

- Paginação com medição física de linhas e alternativas moderadas de densidade; sem agrupamento indivisível de ramificações.
- Prévia paginada, modo de ajuste em uma página, automático e tamanho real; validação cruzada com o PDF direto.
- Mantidos colunas, pesos, níveis, conectores, cores, seleção e catálogo.
- Aviso quando a seleção não cabe em uma página dentro dos limites de legibilidade.

# V2.3.17-beta.1 — blocos hierárquicos no MOC

- Faixas de grupo com nível explícito, trilhos de conexão reforçados, delimitação dos ramos e mais espaço na coluna Campo.
- Mapa vetorial opcional com pais de contexto destacados, sem alterar a seleção. Tabela continua sendo a única saída padrão.
- Identificação da versão no PDF e referências versionadas de CSS/JS para reduzir cache antigo.
- Paginação tenta manter pequenos ramos juntos; preserva cabeçalhos de continuação.
- Catálogos, seleção progressiva e menu simplificado preservados.

# V2.3.16-beta.1 — árvore gráfica contínua na impressão MOC

- A coluna Campo utiliza linhas de continuidade, bifurcações e encerramentos calculados pelos caminhos de pai e filhos do catálogo, preservando a profundidade original.
- Pais ausentes são indicados como contexto textual, sem linhas adicionais nem mudança da seleção.
- Destaques por nível, maior largura da coluna Campo e conectores vetoriais nos dois motores.
- Paginação do navegador a partir de clone da tabela, com cabeçalhos de continuação e caminho de contexto; PDF direto também identifica continuações.
- Mantida a impressão exclusiva do MOC e o menu simplificado. Catálogos inalterados.

# V2.3.15-beta.1 — hierarquia do MOC na impressão

- Prévia e impressão reutilizam a travessia hierárquica da tabela MOC e somente depois filtram os registros selecionados.
- PDF direto respeita profundidade, conectores, cor de grupo e negrito; larguras compartilhadas com HTML.
- Título editorial e cabeçalhos repetidos em páginas seguintes.
- Preservados seleção progressiva, menu simplificado e saída exclusiva MOC.

# V2.3.14-beta.1 — simplificação de controles

- Seleção concentrada no Leiaute do MOC; Central de impressão sem segunda árvore ou lista de revisão repetida.
- Retirada de campos diretamente na prévia; atualização automática; observações controladas pela coluna.
- Remoção de dois atalhos de impressão redundantes, link duplicado e referência fixa no menu.
- Catálogo recebido preservado, incluindo os 1.173 registros da extração HTML.

## V2.3.13-beta.1 — 26/11/2026

- Impressão e PDF exclusivamente do Leiaute do MOC com os registros marcados, sem capa, sumário, árvore, dicionário ou diagrama.
- Central simplificada; papel, orientação, colunas, observações e seleção preservados.

## V2.3.12-beta.1 — 26/11/2026

- A seta individual do Leiaute MOC seleciona o registro expandido e seus filhos diretos visíveis, progressivamente.
- Recolher mantém a seleção; filtros, expansão global e botões +/− filhos permanecem independentes.

## V2.3.11-beta.1 — 26/11/2026

- Removida a faixa de atalhos “Divisões XML neste grupo” do Leiaute MOC em todos os grupos.
- Mantidos títulos, contagens, tabelas, expansão individual, seleção e impressão.

## V2.3.10-beta.1 — 26/11/2026

- Navegação reduzida a quatro telas: MOC, Oracle, Atualizações e Central de impressão.
- Árvore, dicionário, diagrama e XSD retirados da navegação, preservados internamente para relatórios e processamento.
- Removido o atalho do MOC para a tela de diagrama. Seleção reversível e PDF horizontal preservados.

## V2.3.9-beta.1 — seleção reversível de filhos (25/11/2026)

- Botões de seleção de ramificações alternam entre marcar e desmarcar o mesmo conjunto (nó + descendentes).
- Estado parcial completa a seleção; estado completo permite limpar sem afetar outras ramificações.
- A ação e os rótulos são compartilhados entre MOC, árvore, ficha técnica, diagrama e Central de Impressão.
- Preservados seleção individual, filtros, expansão, catálogo e geração de PDF da V2.3.8.

## V2.3.8-beta.1 — diagrama horizontal e PDF direto (25/11/2026)

- Diagrama horizontal por padrão, com a Central de Impressão seguindo o formato da tela ou uma escolha explícita.
- Árvore horizontal paginada por caminhos, com caixas arredondadas e curvas pai-filho; sem seleção implícita de irmãos ou descendentes.
- PDF direto local, vetorial e pesquisável para os modos integrados e diagramas, com dimensões físicas A4/A3 e /Rotate 0; não depende do driver Windows.
- Mantida impressão nativa, com dimensões CSS explícitas e aviso de orientação; preservadas as oito telas, o catálogo e a seleção compartilhada.
- Teste de regressão reproduz os 13 campos do PDF do usuário e valida três configurações físicas do PDF, além da impressão nativa e do catálogo inteiro.

## V2.3.7-beta.1 — seleção e impressão integradas (25/11/2026)

- Unificados os atalhos Imprimir selecionados nas quatro telas, sempre abrindo o relatório integrado.
- Adicionado modo integrado de registros visíveis, independente da seleção manual e do catálogo completo.
- Diagrama de impressão SVG com conectores reais, três formatos, paginação e referências de continuidade.
- Revisados controles de seleção explícita e contagens na Central de Impressão; preservados dados, oito janelas e publicação.
- Novo teste de navegador e três PDFs de demonstração.

## V2.3.6-beta.1 — GitHub Pages e validação (25/11/2026)

- Corrigidos os gatilhos de `index.html` e `.nojekyll` em `.github/workflows/publicar_paginas.yml`.
- Preservada a ação `actions/upload-pages-artifact@v4` e a publicação `actions/deploy-pages@v4`.
- Nenhuma alteração no código das oito janelas, no catálogo ou na seleção integrada.

# V2.3.5-beta.1 — seleção única e relatório integrado (25/11/2026)

- Integrados os checkboxes de seleção nos quatro módulos MOC, Árvore XML, Dicionário e Diagrama SVG.
- Distinguidas as ações: filtrar, expandir, marcar nó isolado e selecionar descendentes de forma explícita.
- Adicionado controle individual em cada cartão SVG, estado sincronizado e contagem de seleção.
- Ajustada a árvore de seleção para não repetir grupos quando o pai pertence a grupo editorial diferente.
- Central de Impressão: quatro seções independentes, todas ativas inicialmente, com prévia integral e remoção de campos.
- MOC e dicionário imprimem apenas registros marcados; árvore e diagrama exibem ancestrais exclusivamente como contexto.
- Incluído modo explícito para imprimir todos os registros do catálogo carregado, sem alterar a seleção manual.
- Ajustadas quebras de página, capa e sumário; PDF de teste B02/W38 A4 paisagem, seis páginas e texto pesquisável.
- Acrescentado teste de regressão Node e atualizada automação de validação do GitHub.
- Preservadas as oito janelas e a base demonstrativa de 196 nós. A importação integral do MOC e XSD permanece pendente.

# V2.3.4 — expansão progressiva e três modos distintos de impressão (2026-11-24)

- Corrigido o diagrama de profundidade fixa: expansão `+ / −` individual por ramificação, com estado preservado ao alternar formatos.
- Visão inicial resumida, expansão de ancestrais na pesquisa, expansão total apenas por ação explícita.
- Três modos de impressão independentes: visualização atual, catálogo completo e seleção manual; sem modificar os nós abertos ao imprimir.
- Prévia e impressão usam os mesmos registros; PDF usa cartões hierárquicos pagináveis, texto pesquisável, recuos e referência de grupo por página.
- Corrigido o bloqueio da impressão atual quando nenhum campo estava marcado manualmente.
- Nova lógica isolada em `diagram-state.js`, com teste Node e CI atualizado.
- Gerado PDF de exemplo do Grupo W e PDF do catálogo disponível (196 nós). Não representa cobertura oficial completa.
- Nenhuma tela anterior, dado, regra de impressão selecionada nem banco de dados foi removido.

# V2.3.3 — seleção manual independente de filtros (2026-11-24)

- Removida a seleção inicial automática de todos os 196 registros.
- Dicionário: filtro por subgrupo, checkbox por campo, checkbox coletivo e estado parcial, botões de seleção filtrada/toda a base e visualização apenas de selecionados.
- Seleção compartilhada entre dicionário, MOC, árvore, diagrama e Central de Impressão, sem eliminar marcações anteriores.
- Impressão: exclusividade do conjunto marcado, bloqueio se vazio, prévia com remoção de itens e seleção de colunas MOC.
- Elementos de contexto não contam como selecionados; chaves internas diferenciam ocorrências homônimas quando houver informação de caminho.
- Testes de fluxo com B02/W38, validação do PDF, regressões de navegação e testes estáticos.
- Preservadas as oito telas e o leiaute conhecido, sem migração de dados.

# Histórico de versões

## V2.3.2-beta.1 — 24/11/2026

- Ajustada entrada do GitHub Pages quando a publicação está configurada como `main / (root)`: novo `index.html` na raiz encaminha ao aplicativo em `public/`.
- Adicionado `.nojekyll` para evitar processamento Jekyll da entrada no modo branch.
- Incluído o arquivo raiz no gatilho do workflow de publicação via GitHub Actions, sem modificar a estrutura do aplicativo.
- Incluído teste de regressão para verificar que as **oito janelas restantes** aparecem no menu e possuem telas correspondentes nos dois HTMLs, com `Leiaute do MOC` como tela inicial e **sem Visão Geral**.
- Preservadas integralmente as telas existentes, o catálogo demonstrativo, as regras de impressão, diagramas e JavaScript do aplicativo.


## V2.3.1-beta.1 — 24/11/2026

- Removida a página **Visão Geral** e seu item de navegação.
- Tela inicial alterada para **Leiaute do MOC**.
- Removidas as chamadas do painel executivo que deixaram de ter interface.
- Atualizados testes e HTML offline independente.
- Preservados catálogo, diagrama, explorador, dicionário e Central de Impressão.
- No pacote completo, mantido o workflow de GitHub Pages já corrigido e aprovado no repositório, sem incluí-lo na atualização incremental.


## V2.3.0-beta.1 — 24/11/2026

**Base:** V2.2.1. Não houve reconstrução do sistema.

- Nova Visão Geral com indicadores calculados, distribuição por grupos, profundidade hierárquica e modo apresentação.
- Central de Impressão com árvore selecionável, suporte a níveis internos e elementos individuais; seleção parcial e múltiplos grupos.
- Salvar, carregar e excluir conjuntos de impressão em `localStorage` com validação de chaves existentes.
- Dicionário com ordenação, escolha de colunas e seleção de campos para impressão; CSV respeita filtros e colunas visíveis.
- Prévia/PDF limitados à seleção; nós pais não selecionados incluídos apenas como **contexto** e diferenciados visualmente.
- Link de impressão a partir da ficha do explorador; impressão por campos filtrados do dicionário.
- Publicação preparada para GitHub Pages; fallback para JSON versionado em site estático, scripts de geração HTML offline e cópia de snapshots.
- Adicionados testes automatizados de seleção e fluxo de impressão; registros técnicos e instruções de publicação.

**Permanecem pendentes:** importação integral do MOC e dos XSD oficiais, confirmação de deploy real, XLSX filtrado, histórico agendado em hospedagem. Nenhum banco de produção foi modificado.

## Versões anteriores

Consultar `RELATORIO_TECNICO_V2.md`, `RELATORIO_TECNICO_V2_1.md`, `RELATORIO_TECNICO_V2_2.md` e `RELATORIO_TECNICO_V2_2_1.md` incluídos para preservar o histórico.
