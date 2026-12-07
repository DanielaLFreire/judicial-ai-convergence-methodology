# Parecer de revisor sênior (simulado) — pacote completo, 4 dez 2026

Escopo: artigo (`manuscript/main_B_JCLLT.tex`), Material Suplementar (S0–S9), protótipo (`rules.yaml`, `verify.py`, 18 testes), carta ao editor. Verificações mecânicas feitas: status das 20 regras entre tabela e `rules.yaml`; execução do verificador nos quatro registros contra o texto da §8.4; somas das tabelas do mapeamento do CNJ e da sonda; 18 testes; metadados dos PDFs; busca de strings identificadoras.

## Recomendação
Minor revision (aceitável para submissão após os itens de autor). Contribuição clara e bem delimitada; o ponto forte é a estratificação [B]/[M]/[F] aplicada até às regras. O principal risco é de percepção: a avaliação é toda feita pelos autores.

## Corrigido nesta rodada
1. **Contradição interna na §6.7.** O parágrafo "Precedence" dizia que [B] prevalece sobre [M], enquanto a semântica dizia que a severidade controla e o status só desempata. Unificado: severidade primeiro, status só desempata, [F] consultivo. README do protótipo alinhado.
2. **Contradição na §7.** O Minimum Evidence Package tratava a ausência de "item obrigatório" como não conformidade crítica, mas os itens 11 (IEP) e 12 (Refutation Logs) são [F] e, pelas regras, [F] nunca declara não conformidade crítica. Agora: ausência dos itens 1–10 = prima facie crítica; itens 11–12 = achado consultivo.
3. **R7 sem âncora legal.** Passa a citar CPC arts. 926–927 e 489 §1º VI (texto consolidado conferido), mantendo prazo e suspensão como [M]. Incluído na bibliografia e no `rules.yaml`.
4. **Catálogo C.2** marcava "[M]" para um gatilho que é a regra R3c [F]. Corrigido.
5. **Resumo** não mencionava a verificação executável nem a sonda. Incluídas.
6. **Registro "compliant"** passou a declarar explicitamente que não há evento adverso (`adverse_event_identified_at: null`): zero lacunas de evidência.
7. **Governatori & Mullins (2019):** páginas 181--186 acrescentadas à referência.
8. **README do protótipo:** contagem de testes (16 → 18), rótulo "defeasible deontic" e item de precedência desatualizados.

## Pontos que permanecem (não corrigíveis sem o autor ou sem dados)
- **Validação só interna.** Critérios, exercícios e regras são do mesmo grupo. A §8.6 já declara isso; mantenha a formulação "consistência interna, não validade externa" em qualquer resposta aos revisores.
- **Sonda do STJ Logos.** Um único tribunal, só fontes públicas, uma data de leitura. A redação evita acusar descumprimento, o que está certo. Verifique o catálogo público do CNJ (art. 25) antes de submeter, pois "classe de risco não encontrada" depende disso.
- **Limites de palavras.** O texto está em cerca de 9.990 palavras (contagem do PDF, que inclui cabeçalhos). Declaração de uso de IA, link do código e a carta empurram acima de 10.000; o editor sinalizou flexibilidade, mas confirme por escrito.
- **Anonimato.** Os PDFs e o `.tex` estão sem autor nem metadados. O repositório é privado e traz o nome de usuário na URL: não cite essa URL no manuscrito. Use um espelho anônimo para a revisão e só publique após a decisão.
- **Placeholders de autor:** nome, afiliação, e-mail, declaração de uso de IA, link anônimo, licença, revisores sugeridos, COI, confirmação de que o JAIAF não compartilha texto com o artigo.
- **Referências:** Governatori & Mullins (2019) confirmado (JURIX 2019, FAIA 322, pp. 181–186; páginas podem ser acrescentadas). Os 19 projetos de registro sem classificação na tabela do mapeamento seguem sem explicação (depende de dados do CNJ).

## Verificações que passaram
Status das 20 regras idênticos entre tabela e `rules.yaml`; achados da §8.4 reproduzidos pelo verificador (cenário A: suspensão de revisão por R6 e suspensão de domínio por R7 controlam; R8 vencido; R3c, R9c e R10 consultivos; registro incompleto: 12 lacunas, nenhum "pass"); somas do mapeamento do CNJ (138/157 em registro; demais 157) e da sonda (5 parciais, 1 anunciado, 6 não encontrados); 18/18 testes; compilação sem erros (artigo 14 páginas, suplementar 25).

## Rodada 3 (7 dez 2026): itens do parecer atendidos
- **Anonimato:** gerados `anonymous_code_B.zip` (verificador, regras, registros e testes, sem histórico git; 18 testes passam a partir do arquivo) e `source_B_anonymous.zip` (artigo, suplementar, figuras e classe). Busca por nomes, afiliação e nome de usuário: nenhum resultado. PDFs com autor e título vazios.
- **Limite de palavras:** carta atualizada (cerca de 9.990 palavras, no limite) e oferta de confirmar a flexibilização por escrito.
- **19 projetos sem classificação:** o relatório do CNJ (seção 9.1, p. 10) traz 51 + 42 + 21 + 24 = 138 e não tem linha para os 19 restantes; a lacuna é do próprio relatório e já está declarada na legenda da tabela do mapeamento.
- **Catálogo público do CNJ (art. 25):** não foi possível verificar por busca; a consulta fica com a autora.
