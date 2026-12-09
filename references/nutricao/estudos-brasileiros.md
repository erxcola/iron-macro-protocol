# Estudos brasileiros por tema (para citar e contextualizar)

Curadoria feita a partir de periódicos brasileiros de acesso aberto:
- RBNE (Rev. Bras. Nutrição Esportiva);
- Revista de Nutrição (PUC-Campinas, também na SciELO);
- Demetra (UERJ);
- Jornal da Nutrição;
- ABNE.

O corpus completo, com cerca de 4,4 mil registros (título, link e resumo), fica **local** em `~/.nutri-personal/estudos/corpus.jsonl`. Ele não está no repositório. Para achar mais estudos:

```bash
grep -i "creatin" ~/.nutri-personal/estudos/corpus.jsonl | python3 -c "import sys,json;[print(json.loads(l)['titulo'],'|',json.loads(l)['link']) for l in sys.stdin]"
```

**Regra de peso:**
- Diretriz (ABNE 2025, ISSN, ACSM) e meta-análise internacional valem mais que estes estudos. Muitos aqui são pequenos (n=10–50) ou revisões narrativas.
- Use-os para **contexto brasileiro** (qualidade de suplemento vendido aqui, prevalências) e para reforçar o que a diretriz já diz. Nunca para contrariar a diretriz.

## Creatina

- **Com ou sem fase de carga, o resultado é o mesmo:** +~18% de repetições a 70% de 1RM, ganho de ~1,6 kg de massa corporal (água). Ensaio pequeno, n=10. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2636
  - Na prática: 3–5 g/dia contínuo basta; a carga só acelera.
- **Dose aguda não melhorou cognição** em jovens saudáveis (ECR duplo-cego, n=18). RBNE 2025 — https://www.rbne.com.br/index.php/rbne/article/view/2441
  - Não venda creatina "para o cérebro" a jovem descansado.
- **Rótulos de creatina** (26 rótulos, 25 marcas): a maioria descumpre a norma de rotulagem. RBNE 2023 — https://www.rbne.com.br/index.php/rbne/article/view/2194
- **Mapa de evidência** de BCAA, carnitina, creatina, glutamina e HMB: o efeito positivo concentra-se na creatina; os demais são inconsistentes. RBNE 2024 — https://www.rbne.com.br/index.php/rbne/article/view/2250

## Cafeína

- **Em fisiculturistas, não melhorou o 1RM** frente ao placebo. A resposta é individual; testar no treino antes de assumir benefício. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2607
- **Hipertensos:** dose alta eleva a pressão de forma aguda. Cortar café não é tratamento para hipertensão, mas evitar pré-treino com dose alta é. Revisão sistemática, RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2592
- **Cápsulas de cafeína nacionais:** o conteúdo diverge do rótulo. RBNE 2019 — https://www.rbne.com.br/index.php/rbne/article/view/1304
- **Termogênicos com sinefrina + cafeína** (vendidos online): 65% passam do limite de sinefrina e 30% passam de 200 mg de cafeína por dose. Rev. Nutr. 2025 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/16560
  - Não recomendar termogênico.

## Whey e suplementos proteicos — qualidade do que se vende no Brasil

- **Proteína real do whey** variou de **−61,7% a +10,2%** do rotulado. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2604
- **Whey vs proteína vegetal:** a proteína ficou dentro da tolerância de 20%, mas carboidrato e gordura estavam fora em 100% das amostras. RBNE 2025 — https://www.rbne.com.br/index.php/rbne/article/view/2435
- **Metais pesados** (As, Pb, Hg, Ni) apareceram em todas as amostras, sem diferença entre vegetal e animal. Estudo-piloto, RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2652
  - Na prática: proteína da comida primeiro; whey só como conveniência, de marca com laudo de terceiros.
- **Whey e rim:** em modelos animais, sem dano renal (sem dados em humanos com doença renal). Revisão sistemática, RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2626
  - Quem tem doença renal: não usar sem nefrologista.
- **Esteroides não declarados** em suplementos: risco real de doping e de dano à saúde. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2598
  - Isso reforça a ABNE: nada de pré-treino "blend".
- **Pré e pós-treino** (40 rótulos): sem doping declarado, mas com doses altas e combinações de risco. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/7492

## Emagrecimento, déficit e jejum

- **Jejum intermitente vs restrição calórica diária:** sem diferença na maioria dos desfechos (peso, glicemia, lipídeos). Revisão sistemática com 20 ECRs, RBNE 2021 — https://www.rbne.com.br/index.php/rbne/article/view/1595
  - Jejum é preferência, não vantagem metabólica.
- **Musculação + low-carb (<30 g) vs dieta hipocalórica convencional:** a perda de peso foi igual entre os grupos e a massa magra se manteve nos dois. Ensaio de 8 semanas. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/8092
- **Adaptação metabólica:** em 7 dias de restrição, o gasto em repouso caiu ~5%, junto com a perda de massa magra. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/8245
  - Justifica proteína alta e treino de força no cutting, e reavaliar as kcal a cada 2–4 semanas.
- **Restrição calórica em atletas magros:** reduz gordura sem perda relevante de massa magra quando a restrição é discreta. Revisão sistemática, RBNE 2023 — https://www.rbne.com.br/index.php/rbne/article/view/1577
- **Perda rápida de peso** (esportes de combate): desidrata e não melhora desempenho nem resultado. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2641

## Baixa disponibilidade energética (LEA / REDs)

- **47,8% de LEA** em 379 atletas, e a prevalência foi **igual em homens (47%) e mulheres (49%)**. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2642
  - Não é só problema feminino.
- **LEA pode ser não intencional:** treino alto com fome baixa, sem transtorno alimentar envolvido. Rastrear só "transtorno" deixa casos passarem. RBNE 2023 — https://www.rbne.com.br/index.php/rbne/article/view/2107
- Para os limiares (≤30 kcal/kg de MLG), ver `diretriz-abne-2025.md` §1.

## Low-carb / cetogênica e desempenho

- **Cetogênica (<50 g/dia):** é ergolítica em endurance e em alta intensidade, piorando tempo até exaustão, potência e economia. Revisão, RBNE 2018 — https://www.rbne.com.br/index.php/rbne/article/view/1084
  - Coerente com a ABNE: não recomendada para desempenho.

## HMB

- **1,5–3 g/dia** pode ajudar iniciantes; em treinados, a evidência é fraca e a maioria dos estudos tem menos de 4 semanas. Não há recomendação formal. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/9557

## Comportamento alimentar e imagem corporal

- **Mulheres que fazem musculação:** 79% insatisfeitas com o corpo. O risco de transtorno alimentar é maior nas que buscam emagrecer do que nas que buscam hipertrofia. RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2578
  - Atenção ao tom: sem terrorismo com comida e sem metas agressivas.
- **Transtornos alimentares em atletas de elite:** revisão sistemática, RBNE 2026 — https://www.rbne.com.br/index.php/rbne/article/view/2532

## Ultraprocessados (contexto brasileiro)

- Em adolescentes de Campinas, os ultraprocessados respondem por uma parcela grande das kcal (pães e bolos industriais, doces, bebidas açucaradas), mas sem associação com antropometria nesse corte. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/7571
- Em Teresina, consumo de ultraprocessados e indicadores antropométricos por faixa etária. Rev. Nutr. 2023 — https://periodicos.puc-campinas.edu.br/nutricao/article/view/8664
- Leitura: são estudos transversais. Use para justificar comida de verdade como base, sem demonizar um item planejado (ver `padroes-clinicos.md`, doce planejado).

## Outras fontes avaliadas

| Fonte | Uso |
|---|---|
| ABNE — página de artigos (abne.org.br/artigos.aspx) | Resumos comentados de consensos internacionais: IOC REDs 2023, Tríade da Mulher Atleta 2025, PINES 2025 (comida vs suplemento), meta-análise de proteína 2023, cafeína × sono. Bom índice para achar o paper original. |
| Jornal da Nutrição (estudos comentados) | 18 resumos em PT: carboidrato e lipólise, jejum cardiometabólico, tireoide em mulheres, crononutrição. Divulgação; vá ao paper original antes de citar. |
| Núcleo do Conhecimento, SóNutrição | Revisões e TCCs de qualidade variável. Use só como ponto de partida. |
| Rev. Científica Semana Acadêmica 256 (Ávila, 2025) e RevistaFT "nutrição e suplementação de alta performance" | Revisões narrativas fracas, que repetem alegações desatualizadas (ex.: BCAA contra fadiga). **Não citar.** A diretriz ABNE substitui. |
