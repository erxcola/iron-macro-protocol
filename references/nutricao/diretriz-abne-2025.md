# Diretriz ABNE 2025 — Nutrição Esportiva (resumo operacional)

Fonte: Quaresma MVL et al. *Diretrizes de Prática Clínica para Nutrição Esportiva: Associação Brasileira de Nutrição Esportiva*. J Phys Educ 2025;36:e3605. DOI 10.4025/jphyseduc.v36i1.3605. Acesso aberto: https://periodicos.uem.br/ojs/index.php/RevEducFis/article/view/72349 (também na SciELO, revista *jpe*).

Método GRADE, adultos fisicamente ativos e atletas, desfecho = desempenho físico. É a referência brasileira mais forte para esta skill; quando conflitar com texto de blog/TCC, vale a diretriz.

Formato: **recomendação** — evidência / força.

## 1. Avaliação

- **Ingestão alimentar:** use o R24h junto com a história alimentar, foto dos pratos e o método dos múltiplos passos (lista rápida → itens esquecidos → horário/local → detalhes → revisão). — moderada / forte
- **Gasto energético:** quantifique o GET. Para a TMB, Harris-Benedict, Cunningham e Ten-Haaf foram as que menos erraram contra a calorimetria (Ten-Haaf foi a menos heterogênea). Some a atividade via fator atividade ou MET. — moderada / forte
  - MET: 1 MET ≈ 1 kcal/kg/h. As faixas são sedentário 1–1,5, leve 1,6–2,9, moderado 3–5,9 e vigoroso ≥6.
  - Nesta skill o `macros.py` usa Mifflin/Katch-McArdle. É compatível: o ponto da diretriz é **estimar o GET e calibrar**, e isso já está em `calculo-macros.md` §5.
- **REDs (deficiência de energia relativa no esporte):** faça o rastreio pela disponibilidade energética (DE) e por questionário validado. — moderada / forte
  - DE = (kcal ingeridas − kcal do exercício) / kg de massa livre de gordura.
  - **≈45 kcal/kg MLG** mantém as funções fisiológicas; **≤30 kcal/kg MLG** é o limiar de risco, principalmente em mulheres (alterações hormonais).
  - Use como alerta junto com outros critérios, nunca sozinho.

## 2. Carboidratos

| Situação | g/kg/dia |
|---|---|
| Exercício leve / baixa intensidade | 3–5 |
| Moderado, ~1 h/dia | 5–7 |
| Endurance, 1–3 h/dia | 6–10 |
| Volume extremo (>4–5 h/dia) | 8–12 |

- **Antes do exercício:** 1–4 g/kg, 1–4 h antes, pensando em endurance e respeitando a tolerância gastrointestinal. — moderada / forte
- **Recuperação rápida (<4–8 h até a próxima sessão):** 1,0–1,2 g/kg/h. Se o carboidrato ficar em 0,8–0,9 g/kg/h, somar 0,3–0,4 g/kg de proteína ajuda na ressíntese de glicogênio.
- **Low-carb e cetogênica para desempenho:** a diretriz **não recomenda**. Não houve superioridade, e há sinais de pior economia em alta intensidade e de piora em ferro, intestino e osso. — moderada / fraca
  - Para musculação recreativa com foco em composição corporal, a dieta pode até ser low-carb por preferência (ver `estrategias.md`). Avise que o rendimento do treino tende a cair.

## 3. Proteína

- **Sedentário:** 0,8–1,0 g/kg/dia.
- **Ativos em geral:** 1,2–2,2 g/kg/dia.
- **Predominantemente aeróbio:** 1,2–1,7 g/kg/dia.
- **Hipertrofia / treino de força:** **1,6–2,2 g/kg/dia**. A dieta hiperproteica dá cerca de +0,5–0,7 kg de massa magra a mais.
- **Em déficit calórico:** **~2,0 g/kg/dia** para preservar músculo.
- **Por refeição:** 20–40 g (≈0,25–0,30 g/kg em jovens, ≈0,4 g/kg em idosos). Com fontes pobres em leucina (vegetais), coloque um pouco mais.
- **Distribuição ao longo do dia:** a evidência é inconclusiva. **O total diário é o que mais importa.**
- **Fonte:** com ingestão ≥1,6 g/kg, whey = soja e vegetal = animal para hipertrofia. A fonte só parece pesar quando a ingestão está abaixo de 1,6 g/kg.

Coerente com `evidencia.md` §1. Na prática da skill: o perfil de ganho de massa fica em 1,8–2,2 g/kg, e o cutting em ~2,0 g/kg ou mais.

## 4. Lipídeos

- **Média de 25–30% do VET; nunca <20%.** — elevada / forte
- Prefira gordura insaturada.
- Não use TCM ou outra gordura de forma aguda antes do treino; não melhora o desempenho e causa desconforto gastrointestinal. — elevada / fraca
- Em DE baixa, reavalie a gordura antes de cortá-la mais (risco hormonal e imune).

Coerente com a regra do `calculo-macros.md`: gordura = max(0,8 g/kg, 20%).

## 5. Micronutrientes e hidratação

- **Vitamina D e ferro:** monitorar e corrigir deficiência (moderada / forte). Para melhorar desempenho em quem não é deficiente, a evidência é baixa e a recomendação fraca. Ver `estrategias.md` §7 (mulheres: ferro e ferritina).
- **Hidratação:** individualizar pela perda de suor (pesar antes e depois do treino). Bebida com sódio só em sessões longas ou com muito suor; em treino de ~1 h, água basta.

## 6. Suplementos (ordem de força)

| Suplemento | Veredito ABNE | Dose prática |
|---|---|---|
| **Creatina monoidratada** | Recomendada para força e esforços curtos e intensos — elevada / forte. Para endurance, não. | 0,03–0,05 g/kg/dia (≈3–5 g) por ≥28 dias, ou carga de 20 g/dia (4×5 g) por 5–7 dias. Tomar junto com refeição com carboidrato melhora a captação. Segura em adultos saudáveis. |
| **Cafeína** | Recomendada — elevada / forte | 3–6 mg/kg ~60 min antes (cápsula). 1–2 mg/kg já funciona. Acima de 6 mg/kg não ganha nada e aumenta ansiedade, tremor e náusea. Genótipo não muda a prescrição. "Treinar o intestino" antes de usar em prova. |
| Beta-alanina, bicarbonato | Alta intensidade de 1–7 min; individualizar pelos efeitos colaterais | Bicarbonato 0,2–0,3 g/kg, 60–180 min antes (dividir a dose reduz o desconforto gastrointestinal). Ver `references/suplementos/evidencia.md`. |
| Nitrato, glicerol | Nicho (endurance, calor) | — |
| Antioxidantes / compostos "anti-dano muscular" | Evidência baixa — fraca | Não prescrever. |
| **Pré-treino multi-ingrediente / rótulo vago** | **Não recomendado** — moderada / forte | Risco de doping não intencional e de substâncias não declaradas. Prefira produto isolado de marca idônea. |

## 7. Como a skill usa isto

1. **Montar dieta:** proteína pela tabela §3, gordura ≥20% (§4), e o carboidrato fecha as kcal (já é a ordem do `calculo-macros.md`).
2. **Pessoa treinando forte em déficit:** proteína ~2,0 g/kg ou mais. Se ela relata fadiga, perda de menstruação ou queda de rendimento, calcule a DE (§1) e suba as kcal se estiver ≤30 kcal/kg MLG.
3. **Pediu cetogênica "para render mais no treino":** explique §2 (não recomendada para desempenho) e ofereça low-carb moderada só se a meta for preferência ou saciedade.
4. **Suplementos:** creatina e cafeína são as únicas recomendações fortes. Descarte pré-treino "blend".
