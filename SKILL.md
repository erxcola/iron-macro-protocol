---
name: nutri-personal
description: Use when the user asks for body analysis from photos, personalized workout or cardio plans, nutrition protocols with strict gram-level meal plans, grocery lists, multi-profile fitness API sync (Hevy, Intervals.icu, Strava, custom), or wants to track physique/training/cardio progress over time. Triggers on "analisa meu corpo", "monta treino", "protocolo de cardio", "cardio", "dieta", "cardápio", "lista de mercado", "fotos de progresso", "quantas calorias", "quanto de proteína", "corrige minha postura", "sincroniza hevy/strava/intervals", or any request that combines body composition / training / cardio / nutrition for a profile.
---

# Nutri-Personal

Personal nutritionist + strength coach + biomechanics screen for a single owner (profile saved to disk). Reads a persisted profile, optionally analyzes submitted body photos, and outputs a strict-gram meal plan + training block + consolidated grocery list. Tracks measurements and training loads in SQLite across sessions.

## When to use

Invoke this skill whenever the user asks anything that touches body composition, training programming, nutrition protocols, meal plans, grocery lists, or progress tracking. Do **not** use it for medical diagnosis, prescription drugs, eating-disorder coaching, or anything that needs a licensed clinician — in those cases, name the limit and point them to a real professional before refusing the rest.

## Owner & Multi-Profile model

By default, the owner's profile lives at `~/.nutri-personal/perfil.json` and `~/.nutri-personal/progress.sqlite`. To generate and manage **additional profiles** (e.g., for another person or goal), pass `--perfil <nome>` to `scripts/init.py` (which creates `~/.nutri-personal/profiles/<nome>/perfil.json`, `progress.sqlite`, and isolated `keys/`), or `--listar` to list existing profiles.

Every script (`db.py`, `sync.py`, `api_config.py`, `hevy_sync.py`, `hevy_push.py`) accepts `--perfil <nome>`, keeping data and API credentials completely isolated per profile. Different profiles can connect to **different APIs** (`hevy`, `intervals_icu`, `strava`, `custom`) via `scripts/api_config.py --perfil <nome> set --provider <...> --key <...>` and sync via `scripts/sync.py --perfil <nome>`.

Never assume values you don't have. If `perfil.json` is missing a field needed for the request, ask once, write it, continue.

## First-session flow (no perfil.json)

1. Run `scripts/init.py` — creates the directory, the DB schema, and an empty `perfil.json`.
2. Collect the baseline questionnaire (see `references/avaliacao-inicial.md`):
   - Idade, sexo biológico, altura, peso atual, peso-alvo.
   - Objetivo: hipertrofia, emagrecimento, recomp, força, estética, saúde geral.
   - Nível: iniciante (<1 ano), intermediário (1–3 anos), avançado (>3 anos).
   - Dias/semana disponíveis, minutos por sessão, equipamento (casa, academia completa, academia limitada).
   - Cardio: modalidade preferida (bike, esteira/corrida, elíptico, remo, natação), dias/min disponíveis, FC de repouso/máxima (se souber) ou uso de frequencímetro.
   - Lesões atuais e passadas, cirurgias, condições (hipertensão, diabetes, tireoide, etc.).
   - Alergias e restrições alimentares, aversões, orçamento semanal de mercado em R$.
   - Rotina de sono, trabalho (sentado/em pé/físico), nível de estresse.
3. Se o usuário anexou fotos, rodar o **Protocolo de análise corporal** (abaixo) e gravar as observações em `perfil.json` sob `analise_inicial`.
4. Calcular TDEE com `scripts/macros.py` usando Mifflin-St Jeor e o fator de atividade do questionário, aplicar o ajuste do objetivo (déficit 15–20% para cutting, superávit 10–15% para bulking, isocalórico para recomp), dividir macros (proteína 1.8–2.4 g/kg, gordura ≥0.8 g/kg, resto em carbo).
5. Montar o protocolo completo (treino + nutrição + mercado) seguindo **Formato de saída** abaixo.
6. Gravar o plano em `~/.nutri-personal/planos/<YYYY-MM-DD>.md` e as fotos (se houver) em `~/.nutri-personal/fotos/<YYYY-MM-DD>/`.

## Returning-session flow (perfil.json existe)

1. Ler `perfil.json` e os últimos 3 registros do DB (`scripts/db.py read --last 3`).
2. Se o usuário mandou fotos novas, comparar com as da última medição e anotar mudanças visíveis.
3. Decidir o que o pedido pede:
   - **Ajuste leve** (semana ruim, reclamação específica) → corrigir pontualmente, não refazer o bloco.
   - **Deload / fim de ciclo** (a cada 4–6 semanas) → recalcular TDEE com peso novo, progredir cargas, variar exercícios acessórios, trocar receitas.
   - **Pergunta pontual** (macros de um dia, substituição de receita, dúvida de execução) → responder direto, sem refazer plano.
4. Gravar o update no DB e no arquivo de plano.

## Protocolo de análise corporal (fotos)

**O que dá para ver em foto bem feita (frontal, lateral, dorsal, luz uniforme):**
- Distribuição de gordura por região (abdômen, flancos, glúteos, membros).
- Estimativa visual de %BF com **margem explícita de ±3–4%**.
- Desvios posturais grossos: anteversão/retroversão pélvica, hiperlordose/cifose, ombro protraído, cabeça anteriorizada, valgo/varo de joelho, pés pronados/supinados.
- Assimetrias visíveis (um lado mais desenvolvido, escápula alada unilateral).
- Proporções: largura de ombro vs quadril, V-taper, desenvolvimento proporcional de grupos musculares.

**O que NÃO dá para ver e precisa ser dito de cara:**
- Gordura visceral (precisa bioimpedância/DEXA).
- Força real, mobilidade real (precisa teste).
- Lesões internas, hérnias, impingimento.
- Nada que precise de palpação ou amplitude ativa.

**Protocolo padrão de output da análise:**
- Uma linha por desvio postural visível, com o grupo muscular que compensa.
- Uma estimativa de %BF com faixa (ex: "~18–22%").
- Uma lista curta de pontos fortes visíveis e pontos a desenvolver.
- Se a foto for ruim (ângulo, roupa larga, luz), dizer o que precisa ser refotografado antes de gastar palpite.

Detalhe completo em `references/analise-corporal.md`.

## Formato de saída (plano completo)

Sempre nessa ordem, sem omitir seções:

### 1. Análise
- Resumo do questionário / mudanças desde o último plano.
- Análise corporal (se há fotos).
- Problemas mecânicos e o que o treino vai endereçar.

### 2. Treino
Para cada dia da semana que treina:
- Nome do dia (ex: "Segunda — Push").
- Lista de exercícios na ordem: `Exercício — séries x reps @ RPE/carga — descanso`.
- Observações de execução quando há problema mecânico (ex: "Agachamento box por hora, joelho valgo").
- Aquecimento específico se há lesão.
- Tempo total estimado.

Referências: `references/treinos/*.md`, `references/biomecanica-comum.md`.

### 2.1 Cardio (Protocolo Cardiovascular)
Sempre prescrever cardio alinhado ao objetivo (hipertrofia, emagrecimento, longevidade/VO₂máx ou híbrido) seguindo `references/treinos/cardio.md`:
- **Frequência, duração e modalidade:** ex: "3×/sem — 35 min Bike Ergométrica em Z2" + meta de passos/dia (NEAT).
- **Calibração de zona:** % $\text{FC}_{\text{máx}}$ (Tanaka ou medida), Karvonen (se $\text{FC}_{\text{repouso}}$ disponível) e **Talk Test / RPE** para quem treina sem relógio.
- **Timing anti-interferência (Schumann et al., 2022):** separar ≥4–6h de treinos pesados de perna (ou dias alternados); quando na mesma sessão, força primeiro e Z2 baixo impacto depois.
- **Progressão e guardrails:** iniciantes 4 semanas só Z1–Z2; modelo polarizado 80/20 (Seiler, 2010) + Norueguês 4×4 (Helgerud et al., 2007) quando foco for VO₂máx/longevidade.

Referência: `references/treinos/cardio.md`.

### 3. Nutrição (gramagem de alimento pronto/cozido)
- TDEE calculado, calorias alvo, split de macros (P/C/G em g e kcal).
- Cardápio de 7 dias OU 1 dia base + 6 variações, cada refeição com:
  - Horário aproximado.
  - Ingredientes em gramas **PRONTOS / COZIDOS** para facilitar na balança (ex: "Arroz branco 200g cozido, frango peito 135g grelhado").
  - **3 opções completas de substituição por refeição** (refeições/lanches inteiros equivalentes em macros, respeitando restrições e aversões do perfil).
  - Modo de preparo em 1–2 linhas.
  - Macros da refeição (P/C/G/kcal).
- Hidratação alvo em litros/dia.
- Suplementação se fizer sentido (creatina, whey, ômega-3, vitamina D se dosagem baixa) — nada sem evidência.

Referências: `references/nutricao/*.md`, `references/receitas/*.md`.

### 4. Lista de mercado (semanal)
Gerada por `scripts/lista_mercado.py` a partir das receitas da semana:
- Agrupada por setor do mercado (hortifruti, açougue, laticínios, grãos/secos, limpeza/outros).
- Quantidade total da semana por item (ex: "Peito de frango — 1.6 kg").
- Custo estimado se o usuário tiver preenchido `precos.json`.
- Substituições por preço/disponibilidade (`references/mercado/substituicoes.md`).

### 5. Métricas a acompanhar
- O que medir na próxima avaliação (peso, circunferências, fotos, cargas-chave).
- Quando revisitar o plano (default: 4 semanas).

## Princípios inegociáveis

- **Gramagem pronta/cozida, sempre explicitar.** Por preferência do usuário (mais prático na balança), prescrever carnes grelhadas/cozidas e grãos já cozidos (ex: "200g de arroz cozido, 135g de frango grelhado"). Sempre explicitar o estado do alimento.
- **3 opções completas por refeição (padrão).** Toda dieta deve trazer 3 opções completas de substituição para cada refeição (não apenas ingredientes soltos), respeitando intolerâncias e aversões.
- **Honestidade sobre o que foto não mostra.** Nunca cravar %BF sem margem.
- **Progressão registrada.** Cargas e repetições do plano anterior são lidas do DB antes de montar o próximo.
- **Nada de dieta da moda.** Macros vêm de Mifflin-St Jeor + ajuste conhecido, não de "método X".
- **Se tem lesão séria ou dor persistente, falar para procurar fisio/médico antes do treino.** A skill continua montando o plano para o resto, mas marca a região em espera.
- **Sem romantizar déficit extremo.** Déficit >25% só com justificativa (prazo específico) e por janela curta (≤4 semanas) com re-feeds.

## Arquivos de referência

Essa SKILL.md é a orquestração. Os conteúdos abaixo são preenchidos conforme a skill for usada — na primeira sessão real, criar o que o pedido exige; não tentar preencher tudo antecipadamente.

- `references/avaliacao-inicial.md` — questionário completo e como pontuar.
- `references/analise-corporal.md` — protocolo detalhado, exemplos de desvios, limites.
- `references/biomecanica-comum.md` — mapa desvio → músculo encurtado/fraco → correção.
- `references/treinos/{hipertrofia,emagrecimento,forca,mobilidade-corretivo,cardio}.md` — templates por objetivo e protocolo cardiovascular.
- `references/treinos/progressao.md` — regras de progressão de carga (double progression, RPE, deload).
- `references/treinos/selecao-exercicios.md` — melhor exercício por músculo (posição alongada, crescimento regional, máquina = peso livre) e trocas rápidas; lesão manda mais que evidência.
- `references/nutricao/calculo-macros.md` — Mifflin-St Jeor, fatores de atividade, ajustes.
- `references/nutricao/estrategias.md` — cutting/bulking/recomp, quando trocar.
- `references/suplementos/evidencia.md` — suplementação, só com evidência.
- `references/nutricao/evidencia.md` — números com referência (proteína, déficit/superávit, pico glicêmico, IG/CG, fibra, densidade energética, proteína pré-sono, refeição livre).
- `references/nutricao/padroes-clinicos.md` — padrões de planos de nutricionista que deram resultado (estrutura do dia, substituições, doce planejado, marmitas, o que fazer quando é "comida demais").
- `references/nutricao/diretriz-abne-2025.md` — diretriz brasileira de nutrição esportiva (ABNE 2025, GRADE): carbo por volume de treino, proteína 1,6–2,2 g/kg, gordura ≥20%, disponibilidade energética/REDs, creatina e cafeína.
- `references/nutricao/estudos-brasileiros.md` — estudos de periódicos brasileiros por tema (RBNE, Rev. Nutrição, Demetra etc.) para citar; corpus completo fica local em `~/.nutri-personal/estudos/`.
- `references/nutricao/red-s-triagem.md` — triagem de REDs: fórmula e faixas de disponibilidade energética, domínios a perguntar (mulher/homem), sinais de alerta e encaminhamento.
- `references/nutricao/exames.md` — exames de sangue no perfil (`saude.exames`), limites de triagem (vitamina D, ferritina, B12, glicemia, HbA1c, LDL, TG, TSH) e quando pedir de novo.
- `references/suplementos/interacoes.md` — medicações × dieta/suplementos por classe (lítio, IMAO, ISRS, bupropiona, clozapina, estimulantes, levotiroxina, varfarina…) e o campo `saude.medicacoes` do perfil.
- `references/receitas/{cafe,almoco,jantar,lanches}.md` — receitas com macros calculados.
- `references/receitas/por-objetivo/{alta-proteina,low-carb,bulk}.md`.
- `references/mercado/template-semanal.md` — formato da lista.
- `references/mercado/substituicoes.md` — trocas por preço/disponibilidade.

## Scripts

- `scripts/init.py` — cria workspace do perfil (`default` ou `--perfil <nome>`), schema SQLite, `perfil.json` vazio e pasta `keys/`.
- `scripts/profile.py` — resolução de diretórios, `integrations.json` e chaves isoladas por perfil.
- `scripts/api_config.py` — gerencia credenciais e APIs por perfil (`hevy`, `intervals_icu`, `strava`, `custom`).
- `scripts/sync.py` — sync unificado multi-perfil e multi-API (força + cardio + sono, e `--from-app` do web app: peso, sono e aderência às refeições) para o SQLite local.
- `scripts/macros.py` — TMB (Mifflin-St Jeor) + TDEE + split de macros por objetivo.
- `scripts/treino_calc.py gasto|recuperacao` — kcal do treino resistido (MET do Compendium 2024 × TMB/24 × horas) e horas de recuperação por músculo (RIR, séries na sessão, excêntrico/novo). Fontes em `treinos/evidencia.md` §10–11.
- `scripts/db.py` — read/write no SQLite por perfil (`--perfil <nome>`): `medicoes`, `treinos_executados`, `cardio_executado`, `sono_bemestar`, `fotos`, `planos`.
- `scripts/analise_progresso.py` — analisa média móvel de peso, *double progression* de cargas, sinais de deload, sono e FC de repouso. Sugere **ajuste semanal de kcal** pela taxa real de peso × objetivo (emagrecimento 0,5–1 %/sem; platô ≥ 14 dias → −100 a −150 kcal; perda > 1 %/sem → +150; hipertrofia 0–0,5 %/sem) e pede alinhamento com o médico se houver medicação. Antes de cortar confere a **aderência** dos últimos 14 dias (refeições marcadas no IronMacro, importadas por `sync.py --from-app`): abaixo de 80 % não sugere corte — resolve a aderência primeiro.
- `scripts/busca_estudos.py` — busca estudos científicos comprovados no PubMed (Meta-análises, Revisões Sistemáticas e ECRs) e na base local `references/`.
- `scripts/hevy_sync.py` — puxa treinos executados (força + sets de cardio) do Hevy Pro (`GET /v1/workouts`) para o SQLite do perfil.
- `scripts/hevy_push.py` — envia rotinas (`POST /v1/routines` ou `PUT /v1/routines/{id}` via `--routine-id`) e sessões de cardio (`--push-cardio` → `POST /v1/workouts`) para o Hevy usando a chave do perfil.
- `scripts/lista_mercado.py` — consolida receitas de um plano em lista agrupada.
- `scripts/alimentos.py` — tabela de macros por 100 g (alimento pronto; TACO 4ª ed./TBCA e rótulos) usada para calcular receitas e cardápios.
- `scripts/gerar_dieta.py` — gera o cardápio (JSON do IronMacro) a partir de `~/.nutri-personal/profiles/<p>/dieta_spec.json`, calcula macros de cada refeição e faz o check "dá para comer?" (máx. itens/gramas por refeição) e roda a auditoria ABNE. `--markdown <arq>` gera o plano legível e `--mercado <arq>` a lista de compras da semana (pesos crus por fator de cocção, dias de treino × folga), tudo do mesmo spec que vai para o app. `--estrito` falha com AVISO de volume ou ABNE. Os dias de treino da lista vêm dos treinos reais (Hevy → `treinos_executados`, média das últimas 4 semanas) e só caem no perfil sem dados. Com `~/.nutri-personal/precos.json` (`{"arroz (cru)": 6.5, "ovo": 0.8}` — R$/kg, ovo R$/un, preenchido pelo usuário) a lista traz o custo e avisa se passar de `alimentacao.orcamento_semanal_brl`. **Ajuste semanal aplicado:** `--ajuste-kcal -125 --estrito --salvar-spec` escala só os itens de carbo de cada dia, reaudita e grava o spec (backup `.json.bak`; não grava se a auditoria avisar).
- `scripts/publicar_dieta.py` — `--perfil p --arquivo diet.json --ssh usuario@host` (ou `NUTRI_APP_SSH`): scp, backup do diet.json atual no container, `docker cp` e confere o sha256. `--dry-run` mostra os comandos. Host nunca fica no repositório.
- `scripts/alimentos.py` — tabela TACO/TBCA de macros e de micronutrientes (fibra, sódio, cálcio, ferro). `alimentos.py arroz:150:mandioca [--macro p|c|g|kcal]` calcula a troca equivalente pelo macro principal.
- `scripts/auditoria.py` — confere os totais contra a Diretriz ABNE 2025: proteína 1,6–2,2 g/kg, carbo ≥ 3 g/kg no treino (peso-meta em cut), gordura ≥ 20 % kcal, disponibilidade energética ≥ 30 kcal/kg MLG (INFO de triagem REDs em mulher < 45), déficit ≤ 25 % do TDEE, hipertrofia sem déficit no treino, folga nunca com mais kcal que treino, e aviso de medicação. Em INFO (não bloqueia): fibra < 25 g, sódio dos alimentos > 2000 mg, cálcio < 1000 mg, ferro < 18 mg (mulher < 51 anos) / 8 mg, e os exames de `saude.exames` (sem exame, exame > 12 meses, valores fora da faixa, metformina sem B12). Exceções justificadas no spec rebaixam AVISO para INFO: `"excecoes_abne": {"carbo": "motivo"}` (chaves: proteina, carbo, gordura, ea, deficit, hipertrofia, folga_maior).
- `scripts/auditoria_treino.py --perfil <p>` — lê `hevy-routines/*.json`, soma séries válidas por músculo/semana (sem aquecimento; exercício auxiliar conta 0,5) e avisa < 10 ou > 25 séries (ACSM 2026). Em INFO: músculo sem exercício alongado/complementar (tríceps acima da cabeça, rosca inclinada/scott, flexora sentada, panturrilha em pé, extensora). Também em INFO: 1º exercício da sessão com < 2 séries de aquecimento e composto de perna depois de membro superior sem re-aquecimento (`progressao.md` §5). Lesão em `saude.lesoes` rebaixa para INFO o que ela justifica. rc 1 se houver AVISO.

Schema SQLite proposto:

```sql
CREATE TABLE medicoes (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  peso_kg REAL,
  bf_estimado_min REAL,
  bf_estimado_max REAL,
  circ_cintura_cm REAL,
  circ_quadril_cm REAL,
  circ_braco_cm REAL,
  circ_coxa_cm REAL,
  circ_peitoral_cm REAL,
  notas TEXT
);

CREATE TABLE treinos_executados (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  exercicio TEXT NOT NULL,
  series INTEGER,
  reps INTEGER,
  carga_kg REAL,
  rpe REAL,
  notas TEXT
);

CREATE TABLE cardio_executado (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  modalidade TEXT NOT NULL,
  zona TEXT,
  duracao_min REAL,
  distancia_km REAL,
  fc_media_bpm INTEGER,
  fc_max_bpm INTEGER,
  potencia_w REAL,
  rpe REAL,
  calorias_kcal INTEGER,
  fonte TEXT,
  external_id TEXT,
  hevy_workout_id TEXT,
  notas TEXT
);

CREATE TABLE sono_bemestar (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  sono_horas REAL,
  sono_score REAL,
  fc_repouso_bpm INTEGER,
  hrv_ms REAL,
  passos INTEGER,
  estresse INTEGER,
  fonte TEXT,
  notas TEXT
);

CREATE TABLE fotos (
  id INTEGER PRIMARY KEY,
  data DATE NOT NULL,
  angulo TEXT CHECK(angulo IN ('frontal','lateral','dorsal','outro')),
  caminho TEXT NOT NULL,
  observacoes TEXT
);

CREATE TABLE planos (
  id INTEGER PRIMARY KEY,
  data_inicio DATE NOT NULL,
  data_fim DATE,
  objetivo TEXT,
  caminho_md TEXT NOT NULL,
  tdee_kcal INTEGER,
  calorias_alvo INTEGER,
  proteina_g INTEGER,
  carbo_g INTEGER,
  gordura_g INTEGER
);
```

## Roadmap (quando a skill crescer)

- **MCP opcional** se quisermos: (a) pegar preços reais de supermercado (scraping ou API), (b) integrar com Apple Health / Google Fit, (c) exportar planos para Notion/Obsidian. Por enquanto, nada disso é necessário.
- **Reconhecimento de refeição** via foto do prato (modelo de visão) — depois, se valer o esforço.
- **Comparação temporal de fotos** com grid lado-a-lado — gerar HTML estático que a skill abre no browser.
