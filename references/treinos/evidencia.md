# Evidência — Treinos

Fonte dos números que a skill usa para montar volume semanal, frequência, proximidade de falha, descanso entre séries, e progressão de carga. Mesma convenção que `nutricao/evidencia.md`: força marcada **forte / moderada / fraca**, DOI quando disponível, atualizar aqui antes de atualizar os templates em `references/treinos/*.md`.

---

## 1. Volume semanal — a base

### 1.1 Pelland et al., 2025 — meta-regressão de volume
- **Força:** forte. Meta-regressão bayesiana multinível de **67 ECRs**, publicada em *Sports Medicine* dezembro 2025. Até hoje é o maior consolidado quantitativo sobre volume para hipertrofia.
- **Achado:**
  - Cada série semanal adicional contribui **~0.24% em hipertrofia** em média.
  - Modelo fracionário (meia-série para exercício indireto, série cheia para direto) ajusta melhor do que contagem binária.
  - Retornos diminuentes visíveis a partir de **~10 séries por músculo por semana**; a curva continua positiva mas cada vez mais plana.
  - Dados confiáveis até **~43 séries/músculo/semana**; acima disso a inferência extrapola e não deve ser base de prescrição.
- **Uso na skill:**
  - **Piso:** 10 séries diretas por músculo por semana para hipertrofia (iniciante arranca em 8).
  - **Alvo intermediário:** 12–20 séries/músculo/semana, com séries indiretas contando como meia.
  - **Teto prático:** 25 séries/músculo/semana; acima disso, evidência fraca e custo de recuperação alto.
  - Volume é a alavanca #1; frequência e intensidade modulam.
- **Ref:** Pelland JC, Remmert JF, Robinson ZP, Hinson SR, Zourdos MC. The Resistance Training Dose Response: Meta-Regressions Exploring the Effects of Weekly Volume and Frequency on Muscle Hypertrophy and Strength Gains. *Sports Med*. 2026;56(2):481-505. PMID 41343037. [DOI:10.1007/s40279-025-02344-w](https://doi.org/10.1007/s40279-025-02344-w)
- **Cautela:** ~79 % homens, idade média ~25 anos, volume médio dos estudos ~8 séries/músculo/semana. Acima disso a curva é cada vez mais extrapolada; aplicar a mulheres e mais velhos é suposição.

### 1.2 Frequência semanal
- **Força:** moderada para "não importa com volume igual"; certeza GRADE baixa a muito baixa para distinguir 1, 2 ou 3×.
- **Achado:**
  - Boutagy & McKean 2026 (meta-análise, 16 ECRs com volume semanal igualado, 380 pessoas, ≥6 semanas): efeito da frequência **trivial e não significativo** (g = −0,06; IC95 −0,24 a 0,13; I² = 0 %). 1× vs 3×: pequeno e não significativo a favor de 3× (g = −0,23; IC95 −0,57 a 0,10). Nenhum moderador significativo (só detectaria efeitos grandes). A maioria mediu espessura muscular. **Preprint, sem revisão por pares.**
  - Pelland 2026 e ACSM 2026 (§6b) vão no mesmo sentido: frequência é forma de distribuir o volume, não alavanca própria.
  - Lopez 2021 (§4.2): em quem já treina, mais sessões se associaram a mais hipertrofia, mas sem igualar volume.
- **Uso na skill:**
  - Primeiro fixar as séries semanais por músculo, depois dividir.
  - Até 12 séries/semana por músculo: 1× ou 2× tanto faz.
  - Acima de ~10 séries por músculo numa só sessão, dividir em 2–3× por **prática** (qualidade das últimas séries, duração do treino), não porque a frequência em si faça crescer mais.
- **Reanálise (Boutagy & McKean, SportRxiv 2026):** com os dados de Pelland 2026 (220 efeitos, 35 ECRs, 926 pessoas), o volume semanal previu hipertrofia (b = 0,177 por ln de série; IC95 0,084–0,270), e **dividir o mesmo volume em mais sessões não acrescentou nada** (−0,049; IC95 −0,165 a 0,067; nos ensaios com volume igualado, 0,016). Para força houve sinal nominal a favor de dividir (0,161; IC 0,030–0,292), que some dentro dos estudos (0,074; IC −0,014 a 0,162). Amostra majoritariamente masculina, 1–4 sessões por músculo, até ~12 séries por sessão. Preprint. Ref: Boutagy AG, McKean M. Weekly volume, not its division into sessions, predicts hypertrophy: a re-analysis of a published dose-response dataset. *SportRxiv*. 2026. [DOI:10.51224/sportrxiv.1100](https://doi.org/10.51224/sportrxiv.1100)
- **Ref:** Boutagy AG, McKean M. Resistance Training Frequency and Muscle Hypertrophy: A Systematic Review and Meta-Analysis of Volume-Equated Trials. *medRxiv* preprint v4, nov 2026. [DOI:10.64898/2026.10.07.26365015](https://doi.org/10.64898/2026.10.07.26365015)

### 1.3 Schoenfeld, Ogborn & Krieger (2017) — meta-análise clássica de volume
- **Força:** forte. Revisão sistemática e meta-análise de 15 estudos (*Journal of Sports Sciences*).
- **Achado:** relação dose-resposta clara entre séries semanais e hipertrofia; **≥10 séries/músculo/semana** produziu ganhos significativamente maiores (9,8%) do que 5–9 séries (6,6%) ou <5 séries (5,4%).
- **Ref:** Schoenfeld BJ, Ogborn D, Krieger JW. Dose-response relationship between weekly resistance training volume and increases in muscle mass: A systematic review and meta-analysis. *J Sports Sci*. 2017;35(11):1073-1082. [DOI:10.1080/02640414.2016.1210197](https://doi.org/10.1080/02640414.2016.1210197)

### 1.4 Baz-Valle et al. (2022) — volume ótimo em indivíduos treinados
- **Força:** moderada–forte. Revisão sistemática específica para sujeitos treinados (*Journal of Human Kinetics*).
- **Achado:** faixa de **12–20 séries/músculo/semana** representa o padrão ótimo para hipertrofia em treinados; volumes acima de ~20 séries não mostraram vantagem consistente na maioria dos grupos musculares e elevaram risco de fadiga acumulada.
- **Ref:** Baz-Valle E, Balsalobre-Fernández C, Alix-Fages C, Santos-Concejero J. A Systematic Review of the Effects of Different Resistance Training Volumes on Muscle Hypertrophy. *J Hum Kinet*. 2022;81:199-210. [DOI:10.2478/hukin-2022-0017](https://doi.org/10.2478/hukin-2022-0017)

### 1.5 Currier et al. (2023) — prescrição multissérie e frequência (network MA)
- **Força:** forte. Network meta-análise de **192 estudos** publicada no *British Journal of Sports Medicine*.
- **Achado:** protocolos **multissérie** superam consistentemente série única para hipertrofia e força, e combinar carga moderada-alta com **2–3×/semana** entrega o melhor equilíbrio prático entre adaptação e aderência.
- **Ref:** Currier BS et al. Resistance training prescription for muscle strength and hypertrophy in healthy adults: a systematic review and Bayesian network meta-analysis. *Br J Sports Med*. 2023;57(18):1211-1220. [DOI:10.1136/bjsports-2023-106807](https://doi.org/10.1136/bjsports-2023-106807)

### 1.6 Steele et al. (2026) — 9 vs 36 séries fracionárias em treinados (contraponto)
- **Força:** fraca–moderada. ECR multicêntrico pré-registrado (22 locais), 120 treinados randomizados, 87 terminaram, 12 semanas. Hipertrofia estimada por circunferência menos dobra cutânea (medida grosseira). **Preprint.**
- **Achado:** 9 e 36 séries fracionárias/semana deram resultado **equivalente** no braço e na coxa (diferença 0,023; IC90 −0,044 a 0,091; teste de equivalência p = 0,032). O ganho no tempo foi pequeno nos dois grupos (0,087).
- **Uso na skill:** reforça que o retorno de volume alto em treinados é incerto e pequeno. Não muda o piso de ~10 séries (§1.1), mas justifica **não empurrar acima de ~20** quando recuperação, tempo ou adesão estão apertados.
- **Ref:** Steele J, Gschneidner N, Carlson L, Fisher JP. A test of higher and lower fractional volumes of resistance training upon arm and thigh muscle area: A multi-site randomised trial. *SportRxiv*. 2026. [DOI:10.51224/sportrxiv.810](https://doi.org/10.51224/sportrxiv.810)

### 1.7 Remmert et al. (2026) — teto de volume por sessão

Publicado em *Sports Medicine* (dez 2026; [DOI:10.1007/s40279-026-02590-6](https://doi.org/10.1007/s40279-026-02590-6)), com os mesmos achados do preprint ([SportRxiv 537](https://doi.org/10.51224/srxiv.537)).

- O ganho cresce com as séries por sessão, mas com retorno decrescente.
- Ponto em que mais séries deixam de dar vantagem detectável:
  - **~11 séries fracionárias** por músculo por sessão para hipertrofia;
  - **~2 séries diretas** para força.
- Há poucos dados com volumes muito altos por sessão. Não dá para dizer se passar disso **atrapalha**, só que não ajuda de forma detectável.
- **Uso na skill:** acima de ~10 séries do mesmo músculo numa sessão, divida em mais dias. Isso casa com a frequência ≥2×/sem do §1.2.

---

## 2. Proximidade de falha — o quanto empurrar

### 2.1 Robinson et al., 2024 — meta-regressão RIR vs hipertrofia
- **Força:** moderada–forte. Meta-regressão de 55 estudos; inclinação positiva mas modesta.
- **Achado:**
  - **Hipertrofia:** proximidade a falha importa — inclinação a favor de RIR baixo, mas efeito médio pequeno (~0.5% por RIR a menos). Treinar com 0–3 RIR captura a maioria do estímulo.
  - **Força:** relação essencialmente plana. Levar à falha não ajuda ganho de força e **prejudica** qualidade técnica no próximo set.
- **Uso na skill:**
  - Hipertrofia: **1–3 RIR** em compostos, 0–1 RIR em isoladores. Falha absoluta apenas no último set do exercício, ocasional.
  - Força: **2–4 RIR**. Zero falha em agachamento/deadlift/supino pesado — custo de SNC alto, retorno zero.
- **Ref:** Robinson ZP et al. Exploring the Dose–Response Relationship Between Estimated Resistance Training Proximity to Failure, Strength Gain, and Muscle Hypertrophy: A Series of Meta-Regressions. *Sports Medicine*. 2024. [Semantic Scholar](https://www.semanticscholar.org/paper/Exploring-the-Dose%E2%80%93Response-Relationship-Between-to-Robinson-Pelland/21e9295d1d3c1f07fe73d9d9796410ecae4a508f)

### 2.2 Refalo 2023 — failure vs. não-failure direto
- **Força:** moderada. Meta-análise de 15 estudos.
- **Achado:**
  - Qualquer definição de falha vs não-falha: vantagem **trivial** para falha (ES = 0,19; IC95 0,00–0,37), sem efeito de volume-carga nem de carga relativa.
  - Só falha muscular momentânea vs não-falha: **sem diferença** (ES = 0,12; IC95 −0,13 a 0,37).
  - Perda de velocidade >25 % vs 20–25 %: **sem diferença** (ES = 0,08). Sugere relação não linear: chegar perto da falha basta, ir até ela acrescenta pouco.
  - Poucos estudos em treinados; custo de fadiga maior com falha.
- **Uso na skill:** falha não é obrigatória para crescer. É ferramenta ocasional (última série de isolador), não protocolo.
- **Complemento:** a revisão de escopo do mesmo grupo (protocolo pré-registrado no OSF, mzwkg) junta os dados de fadiga: ir até a falha aumenta a fadiga neuromuscular, o dano muscular e o desconforto em relação a parar perto dela, e a recuperação demora mais. Também aponta que a estimativa de RIR é imprecisa quando a série para longe da falha. Ref: Refalo MC, Helms ER, Hamilton DL, Fyfe JJ. *J Sports Sci*. 2022;40(12):1369-1391. [DOI:10.1080/02640414.2022.2080165](https://doi.org/10.1080/02640414.2022.2080165)
- **Ref:** Refalo MC, Helms ER, Trexler ET, Hamilton DL, Fyfe JJ. Influence of Resistance Training Proximity-to-Failure on Skeletal Muscle Hypertrophy: A Systematic Review with Meta-analysis. *Sports Med*. 2023;53:649-665. [DOI:10.1007/s40279-022-01784-y](https://doi.org/10.1007/s40279-022-01784-y)

### 2.3 Estudo 2025 — 4-6 RIR vs 1-3 RIR vs 0-3 RIR vs 0 RIR em treinados
- **Força:** moderada. ECR 2025 em homens treinados, publicação arbitrada em journal de S&C.
- **Achado:** grupos 0–3 RIR e 0 RIR não superam 1–3 RIR em hipertrofia; grupo 4–6 RIR (longe demais da falha) fica atrás. "Sweet spot" prático = **1–3 RIR**.
- **Ref:** [The Effect of Resistance Training Proximity to Failure on Muscular Adaptations and Longitudinal Fatigue in Trained Men (2025)](https://journal.iusca.org/index.php/Journal/article/download/393/507)

### 2.4 O que conta como série válida (regra da skill)
- **Conta (série cheia):** série de trabalho terminada a **0–3 reps da falha** (RIR 0–3), com amplitude completa ou parcial alongada (§6). É a faixa em que a §2.1–2.3 mostra quase todo o estímulo.
- **Não conta:** séries de aquecimento e preparatórias (§5.6, §6c), e séries paradas a 4+ reps da falha (o grupo 4–6 RIR ficou atrás na §2.3).
- **Conta como meia:** músculo trabalhado de forma indireta no exercício (ex.: tríceps no supino), como no modelo fracionário da §1.1.
- **Técnicas de intensidade:** bloco de myo-reps = 2–3 séries (§5.7).
- **Cautela:** estimar RIR é impreciso, principalmente longe da falha (Refalo 2022, §2.2). Na dúvida, a última série de cada exercício pode ir até 0–1 RIR para calibrar.
- **Uso:** `scripts/auditoria_treino.py` soma só séries de trabalho; séries marcadas como aquecimento no Hevy ficam de fora.

---

## 3. Descanso entre séries

### 3.1 Schoenfeld et al., 2016 — rest intervals e hipertrofia
- **Força:** moderada. ECR cruzado em homens treinados.
- **Achado:** **3 minutos** entre séries de compostos geram mais hipertrofia e força do que 1 minuto. Em isoladores a diferença se dilui.
- **Uso na skill:**
  - Compostos pesados (agachamento, deadlift, supino, remada): **2–3 min**.
  - Compostos leves + isoladores de músculos grandes: **90 s – 2 min**.
  - Isoladores pequenos (bíceps, panturrilha, lateral): **~90 s** (60 s só se faltar tempo, ver §3.2).
- **Ref:** Schoenfeld BJ et al. Longer Interset Rest Periods Enhance Muscle Strength and Hypertrophy in Resistance-Trained Men. *J Strength Cond Res*. 2016;30(7):1805-12. [DOI:10.1519/JSC.0000000000001272](https://doi.org/10.1519/JSC.0000000000001272)

### 3.2 Singer et al., 2024 — meta-análise bayesiana de descanso e hipertrofia
- **Força:** moderada–baixa. 9 ECRs, 19 medidas, heterogeneidade alta.
- **Achado:**
  - Hipertrofia acontece com qualquer descanso. Há **pequena vantagem para >60 s** (braço SMD 0.13, coxa 0.17 a favor do descanso maior, intervalos cruzando zero), provavelmente porque descanso curto derruba o volume de carga.
  - **Acima de ~90 s não apareceu ganho extra** de hipertrofia.
  - Treinar até a falha ou não **não mudou** essa relação.
  - Contradiz a recomendação clássica da NSCA de 30–90 s para hipertrofia.
- **Uso na skill:**
  - Piso de **≥90 s** em quase tudo. Não usar descanso curto como "técnica de hipertrofia".
  - Os 2–3 min nos compostos pesados (§3.1) continuam valendo para manter reps e carga, não por haver mais hipertrofia depois de 90 s.
  - Se o tempo de treino for o gargalo, encurtar descanso de isolador para 60–90 s é aceitável. Melhor do que cortar séries.
- **Ref:** Singer A et al. Give it a rest: a systematic review with Bayesian meta-analysis on the effect of inter-set rest interval duration on muscle hypertrophy. *Front Sports Act Living*. 2024;6:1429789. [DOI:10.3389/fspor.2024.1429789](https://doi.org/10.3389/fspor.2024.1429789)

---

## 4. Faixa de repetições

### 4.1 Schoenfeld et al., 2017 — rep range meta-análise
- **Força:** moderada–forte. Meta-análise de 21 estudos.
- **Achado:** hipertrofia **similar em faixas de 6–30 reps** desde que levadas próximo à falha; força superior em cargas ≥65% 1RM.
- **Uso na skill:**
  - Compostos para força: **3–6 reps** @ 80–90% 1RM.
  - Compostos para hipertrofia: **6–12 reps** @ 65–80% 1RM.
  - Isoladores para hipertrofia: **8–15 reps** @ 60–75% 1RM.
  - Reps altas (15–30) ocasionais em isoladores para variedade de estímulo metabólico.
- **Ref:** Schoenfeld BJ et al. Strength and Hypertrophy Adaptations Between Low- vs. High-Load Resistance Training: A Systematic Review and Meta-analysis. *J Strength Cond Res*. 2017;31(12):3508-3523. [DOI:10.1519/JSC.0000000000002200](https://doi.org/10.1519/JSC.0000000000002200)

### 4.2 Lopez et al., 2021 — carga baixa vs moderada vs alta até a falha (network MA)
- **Força:** moderada–forte. Network meta-análise de 28 estudos, 747 adultos saudáveis, todas as séries até a falha voluntária.
- **Achado:**
  - **Hipertrofia igual** com carga baixa (>15 RM), moderada (9–15 RM) e alta (≤8 RM).
  - **Força maior com carga alta e moderada** do que baixa (SMD 0,60–0,63 e 0,34–0,35); alta vs moderada a favor da alta, não significativo (SMD 0,26–0,28; p = 0,068).
  - Iniciantes crescem mais; em quem já treina, mais sessões se associaram a mais ganho.
- **Uso na skill:**
  - Carga é escolha de conforto, articulação e objetivo de força, não de hipertrofia. Com lesão ou dor articular (ex.: tendinite), reps altas perto da falha são substituto válido.
  - Para manter ou ganhar força, os compostos principais ficam em ≤8–12 RM.
  - Carga baixa só funciona perto da falha: com >15 reps, segurar 0–2 RIR.
- **Ref:** Lopez P, Radaelli R, Taaffe DR, et al. Resistance Training Load Effects on Muscle Hypertrophy and Strength Gain: Systematic Review and Network Meta-analysis. *Med Sci Sports Exerc*. 2021;53(6):1206-1216. [DOI:10.1249/MSS.0000000000002585](https://doi.org/10.1249/MSS.0000000000002585)

---

## 5. Progressão de carga

### 5.1 Double progression
- **Força:** prática consolidada; não um ECR único.
- **Como aplicar:**
  - Definir faixa de reps alvo (ex: 8–12).
  - Manter carga até atingir o teto da faixa em todos os sets com 1–2 RIR.
  - Subir carga (2–5% em compostos, 2.5–5 kg em compostos pesados, 1–2.5 kg em isoladores), voltar ao piso da faixa, recomeçar.
- **Uso na skill:** padrão para iniciante e intermediário. Avançado precisa de blocos ondulatórios e deload.
- **Evidência direta (Plotkin et al., 2022):** ECR, 43 treinados (≥1 ano), 8 sem, 4 exercícios de perna, 4 séries, 2×/sem. Subir carga com reps fixas vs subir reps com carga fixa deu **resultado praticamente igual**: reto femoral levemente a favor de reps (2,8 mm, IC90% −0,5 a 5,8), força (1RM) levemente a favor de carga (2,0 kg, IC −2,4 a 7,8), resto <1 mm / <1%. Sustenta a progressão dupla: somar reps **é** sobrecarga progressiva, útil quando o salto de anilha/halter é grande demais (isoladores, mulheres com cargas baixas).
  - Ref: Plotkin D, Coleman M, Van Every D, et al. Progressive overload without progressing load? The effects of load or repetition progression on muscular adaptations. *PeerJ*. 2022;10:e14142. [DOI:10.7717/peerj.14142](https://doi.org/10.7717/peerj.14142)

### 5.2 Deload
- **Força:** moderada. Prática consolidada + evidência sobre overreaching.
- **Quando aplicar:** a cada 4–6 semanas de progressão linear, ou quando cargas estagnarem 2 semanas consecutivas.
- **Como:** semana com **50–60% do volume** habitual e **-10 a -15% nas cargas**. Técnica preservada, fadiga despejada.

### 5.3 Periodização por Mesociclo e Ondulação Diária (DUP)
- **Força:** moderada–forte. Revisão sistemática e meta-análise comparando periodização linear vs ondulatória (Harries SK et al., 2015, *J Strength Cond Res*; [DOI:10.1519/JSC.0000000000000738](https://doi.org/10.1519/JSC.0000000000000738)).
- **Achado:** quando volume e intensidade médios são equalizados, periodização linear e ondulatória diária (DUP) produzem hipertrofia semelhante, com vantagem prática da **ondulação dentro da semana** (dias pesados de composto 6–8 reps + dias metabólicos/isoladores 10–15 reps no mesmo ciclo, ex.: Push A / Upper ou Lower A / Lower B) para gerenciar fadiga articular e permitir progressão contínua sem estagnar.
- **Uso na skill (mesociclo de 5 semanas):**
  - **S1 (Introdução/Base):** volume prescrito base, `2–3 RIR` para calibrar cargas e amplitude.
  - **S2–S3 (Acúmulo):** manter técnica e buscar `+1–2 reps` por sessão (`1–2 RIR`) ou `+1 série` nos grupos prioritários caso a recuperação (sono/RHR) esteja boa.
  - **S4 (Pico):** `0–1 RIR` controlado nos isoladores e `1 RIR` nos compostos; última semana de sobrecarga antes do descarrego.
  - **S5 (Deload programado):** `50–60%` das séries e `-10 a -15%` na carga (`3–4 RIR`), mantendo o padrão motor.

### 5.4 Autoregulação Feminina (Fases do Ciclo Menstrual)
- **Força:** baixa–moderada. Revisões sistemáticas e meta-análises (McNulty KL et al., 2020, *Sports Medicine*, [DOI:10.1007/s40279-020-01319-3](https://doi.org/10.1007/s40279-020-01319-3)).
- **Achado:**
  - McNulty 2020 (78 estudos, 51 na meta-análise pareada): performance **trivialmente menor na fase folicular inicial** (ES −0.06, CrI −0.16 a 0.04); maior diferença folicular inicial vs folicular tardia (ES −0.14). Qualidade da evidência **baixa** e alta heterogeneidade. Os autores dizem que **não dá para fazer diretriz geral por fase**, e recomendam abordagem individual.
  - Colenso-Semple 2023 (umbrella review de revisões sistemáticas): achados muito variáveis e métodos fracos para confirmar a fase do ciclo. Conclusão dos autores: é **prematuro** dizer que a fase do ciclo muda de forma relevante a força aguda ou a hipertrofia/força a longo prazo. Ref: Colenso-Semple LM et al. *Front Sports Act Living*. 2023;5:1054542. [DOI:10.3389/fspor.2023.1054542](https://doi.org/10.3389/fspor.2023.1054542)
  - Anticoncepcional oral: efeito médio sobre performance ≈ trivial (Elliott-Sale KJ et al., 2020, *Sports Med* 50:1785-1812, [DOI:10.1007/s40279-020-01317-5](https://doi.org/10.1007/s40279-020-01317-5)).
  - Sintomas (fadiga, retenção hídrica, cólica) variam muito de pessoa para pessoa, e é isso que deve guiar o ajuste.
- **Hipertrofia por sexo (Refalo et al., 2025):** revisão sistemática com meta-análise bayesiana de 29 estudos (18–45 anos). Ganho **absoluto** levemente maior em homens (SMD 0,19; HDI 0,11–0,28), puxado pelos membros superiores; nos inferiores não houve diferença. Ganho **relativo** (%) igual (+0,69 %; HDI −1,50 a 2,88). Experiência de treino não mudou isso. Conclusão: mulheres têm o mesmo potencial relativo de hipertrofia; usar o mesmo volume, intensidade e progressão. Ref: Refalo MC, Nuckols G, Galpin AJ, Gallagher IJ, Hamilton DL, Fyfe JJ. Sex differences in absolute and relative changes in muscle size following resistance training in healthy adults: a systematic review with Bayesian meta-analysis. *PeerJ*. 2025;13:e19042. [DOI:10.7717/peerj.19042](https://doi.org/10.7717/peerj.19042)
- **Uso na skill:** **não periodizar o treino por fase** (não há base para "treino pesado só na folicular"). Registrar fase do ciclo quando a pessoa quiser; na janela de sintomas altos, priorizar **RIR conservador (`2–3 RIR`)**, manter proteína/sono e nunca interpretar oscilação hídrica aguda como ganho de gordura ou falha de dieta.

### 5.5 Seleção de Exercícios, Hipertrofia Regional & Anti-Redundância
- **Força:** moderada–forte. ECRs comparando variação vs exercício fixo e revisão sistemática específica.
- **Achado:**
  - **Fonseca et al. (2014):** variar padrões complementares (ex.: agachamento + leg press + avanço) gera hipertrofia mais homogênea entre as cabeças do quadríceps do que repetir apenas agachamento fixo ([DOI:10.1519/JSC.0000000000000539](https://doi.org/10.1519/JSC.0000000000000539)).
  - **Kassiano et al. (2022):** variação *sistemática* melhora hipertrofia regional e força, mas troca excessiva/aleatória ou duplicar movimentos idênticos na mesma sessão cria **redundância** e dilui tensão mecânica e progressão ([DOI:10.1519/JSC.0000000000004258](https://doi.org/10.1519/JSC.0000000000004258)).
  - **Maeo et al. (2021 / 2022):** combinar ângulos com perfis biomecânicos distintos — ex.: flexora sentada vs deitada ([DOI:10.1249/MSS.0000000000002523](https://doi.org/10.1249/MSS.0000000000002523)) e tríceps *overhead* vs neutro ([DOI:10.1080/17461391.2022.2100279](https://doi.org/10.1080/17461391.2022.2100279)) — cobre todo o músculo sem redundância.
- **Uso na skill:** limitar a 2–3 padrões complementares por grupo muscular na semana (um em posição alongada, um composto pesado, opcional um isolador de pico/encurtamento); nunca empilhar dois exercícios idênticos no mesmo ângulo na mesma sessão.

### 5.6 Séries de Aquecimento e Preparatórias (Ramp-Up / Feeder Sets)
- **Força:** moderada para o aquecimento específico; fraca para o aeróbio antes da musculação. Estudos cruzados pequenos (13–15 pessoas).
- **Achado:**
  - **Abad et al. (2011):** 20 min de bike a 60 % da FCmáx + aquecimento específico deram 1RM de leg press ~8,4 % maior que só o específico. Vale para **teste de 1RM**, não para séries de trabalho de hipertrofia ([DOI:10.1519/JSC.0b013e3181e8611b](https://doi.org/10.1519/JSC.0b013e3181e8611b)).
  - **Ribeiro et al. (2014):** 4 séries até a falha a 80 % de 1RM (supino, agachamento, rosca) em 4 condições (sem aquecimento, específico, aeróbio, combinado). **Nenhuma diferença** no total de repetições nem na fadiga entre séries ([DOI:10.2466/25.29.PMS.119c17z7](https://doi.org/10.2466/25.29.PMS.119c17z7)).
  - Os estudos mais novos da §6c vão no mesmo sentido: aquecimento específico melhora a velocidade das primeiras repetições; aeróbio antes não acrescenta.
  - **McGowan et al. (2015)** e **Blazevich & Babault (2019)** são revisões de mecanismo (temperatura, PAPE). Explicam por que aquecer pode ajudar; não medem séries de hipertrofia ([DOI:10.1007/s40279-015-0376-x](https://doi.org/10.1007/s40279-015-0376-x) | [DOI:10.3389/fphys.2019.01359](https://doi.org/10.3389/fphys.2019.01359)).
- **Conciliação:** aeróbio longo antes só se justifica no dia de **teste de 1RM**. No treino de hipertrofia, aeróbio é opcional (3–5 min se estiver frio); o que vale é o aquecimento específico do 1º composto.
- **Uso na skill (protocolo *Feeder Sets*):**
  - **1º composto pesado do dia:** mínimo 2 séries de ~6 reps a ~40 % e ~80 % da carga de trabalho (§6c). Opção mais longa: `50% × 6–8` → `70% × 3–4` → `85% × 1–2`, pausas de 45–90 s, longe da falha.
  - **2º padrão diferente na mesma sessão** (ex.: de supino para remada no Upper): 1 *feeder set* rápido `~65% × 4–5 reps`.
  - **Isoladores posteriores ao padrão já aquecido:** zero *warmup sets*; ir direto para as séries de trabalho.
  - Séries de aquecimento **não contam** no volume semanal (§2.4).

### 5.7 Myo-Reps, Rest-Pause e Drop Sets (Eficiência Temporal)
- **Força:** moderada. Revisão narrativa (*Sports Medicine*) + ECR longitudinal em treinados.
- **Achado:**
  - **Iversen et al. (2021):** supersets antagonistas, *drop sets* e *rest-pause* / *myo-reps* podem reduzir o tempo total da sessão pela metade mantendo hipertrofia equivalente quando a proximidade da falha/volume efetivo é igualada, porém com custo metabólico e fadiga local maiores ([DOI:10.1007/s40279-021-01490-1](https://doi.org/10.1007/s40279-021-01490-1)).
  - **Prestes et al. (2019):** 6 semanas de *rest-pause* em indivíduos treinados produziram hipertrofia e resistência muscular comparáveis ou superiores ao tradicional em menor tempo ([DOI:10.1519/JSC.0000000000001923](https://doi.org/10.1519/JSC.0000000000001923)).
  - **Tsartsapakis et al. (2026)**, meta-análise de 23 estudos em treinados recreacionais: os sistemas avançados dão vantagem **moderada em força** (g = 0,35), mas **nenhuma vantagem relevante em hipertrofia** (g = 0,05, não significativo). Rest-pause teve uma pequena vantagem na hipertrofia ([DOI:10.3390/jfmk11010080](https://doi.org/10.3390/jfmk11010080)).
  - **Vargas-Molina et al. (2026)**, ECR em 23 treinados, 8 semanas, DXA: rest-pause e drop set com sobrecarga progressiva deram ganhos iguais de massa magra (cerca de +1,2 a 1,4 kg) e de supino ([DOI:10.1111/sms.70327](https://doi.org/10.1111/sms.70327)).
  - **Conclusão:** são ferramentas para **economizar tempo**, não para crescer mais.
- **Uso na skill (Myo-Reps seguros):**
  - Aplicar **somente** em isoladores estáveis de final de treino (ex.: elevação lateral, extensora, flexora, panturrilha, rosca/tríceps na polia) quando o tempo estiver curto ou na **S3–S4** de acúmulo.
  - **Execução:** 1 série ativadora `12–15 reps @ 1–2 RIR` → pausa de `15–20 s` (3–5 respirações fundas) → mini-séries de `3–5 reps` com `15–20 s` de descanso entre elas (máx. 3–5 mini-séries ou até perder ≥1 rep da meta).
  - **Proibido** em agachamento, levantamento terra, RDL ou supino pesado (risco técnico e fadiga axial excessiva). Contar o bloco de myo-reps como **2–3 séries efetivas** na soma semanal.

---

## 6. Amplitude de Movimento e Posição Alongada (Stretch-Mediated Hypertrophy)

### 6.1 Wolf et al., 2023 & 2025 — ROM completa vs parciais alongadas
- **Força:** moderada para "ROM completa é um bom padrão"; baixa para "parcial alongada é superior". Meta-análise bayesiana pré-registrada (OSF j96e7, 2023) + ECR em treinados (2025).
- **Achado (meta-análise 2023):**
  - Geral: ROM completa levemente à frente, efeito **trivial** (SMD 0,12; IC95% −0,02 a 0,26; ~2,8% de diferença relativa). Todos os desfechos (força, hipertrofia, potência, gordura) entre 0,05 e 0,2.
  - Parcial em **comprimento longo** vs ROM completa, hipertrofia: SMD −0,28 a favor da parcial, mas **IC −0,81 a 0,16 cruza o zero** (subgrupo exploratório, poucos estudos). Parcial em **comprimento curto**: 0,08 a favor da completa.
  - **Especificidade:** a força cresce mais na amplitude treinada (SMD 0,32 quando o teste se parecia com o treino de ROM completa).
  - Sem diferença clara entre membros superiores e inferiores.
- **Achado (ECR 2025):** 30 treinados, 8 sem, membros superiores, desenho intra-participante (um braço parcial alongada, outro ROM completa), 4 exercícios × 4 séries, 2×/sem. Espessura de flexores e extensores do cotovelo e 10RM no pulldown **iguais**; Bayes factors 0,16–0,3 = suporte moderado para "sem diferença". É o resultado do protocolo OSF 86v2h, financiado por Jeff Nippard (coautor).
- **Conclusão prática:** ROM completa é o padrão. Parcial alongada é alternativa equivalente (variação, preferência, lesão que limita o fim da amplitude), **não** uma vantagem comprovada. O que evitar é parcial **encurtada** como estratégia principal.
- **Uso na skill:** priorizar exercícios que carregam o músculo em posição alongada (ex.: *rosca Scott* ou rosca no cabo com braço atrás do corpo (ver §6.2), *overhead triceps extension*, *seated leg curl*, agachamento profundo/leg press com boa flexão de joelho, crucifixo/supino com alongamento controlado).
- **Refs:**
  - Wolf M, Androulakis-Korakakis P, Fisher JP, Schoenfeld BJ, Steele J. Partial Vs Full Range of Motion Resistance Training: A Systematic Review and Meta-Analysis. *Int J Strength Cond*. 2023;3(1). [DOI:10.47206/ijsc.v3i1.182](https://doi.org/10.47206/ijsc.v3i1.182)
  - Wolf M, Androulakis Korakakis P, Piñero A, et al. Lengthened partial repetitions elicit similar muscular adaptations as full range of motion repetitions during resistance training in trained individuals. *PeerJ*. 2025;13:e18904. [DOI:10.7717/peerj.18904](https://doi.org/10.7717/peerj.18904)
  - Pedrosa GF, Lima FV, Schoenfeld BJ, et al. Partial range of motion training elicits favorable improvements in muscular adaptations when carried out at long muscle lengths. *Eur J Sport Sci*. 2022;22(8):1250-1260. [DOI:10.1080/17461391.2021.1927199](https://doi.org/10.1080/17461391.2021.1927199)
- **Pedrosa 2022 (cadeira extensora, 45 mulheres não treinadas):** parcial **inicial** (100°→65° de flexão, quadríceps alongado) cresceu mais que ROM completa (100°→30°) e que parcial final nas regiões 50–70% do fêmur (reto femoral e vasto lateral). Parcial **final** (encurtada) ficou igual ao controle em 60–70%. Força: cada grupo ganhou mais na amplitude treinada; alternar as duas parciais deu ganho de 1RM igual em todas as amplitudes. Limite: iniciantes, amostra pequena por grupo. Na prática: na cadeira extensora, não cortar a parte de cima (joelho bem dobrado); se for fazer parcial, que seja essa.

### 6.2 Zabaleta-Korta et al., 2023 — perfil de resistência e hipertrofia regional (mulheres)
- **Força:** baixa. ECR pequeno (38 mulheres treinadas recreacionalmente, 9 sem, 4×12 até a falha, 3×/sem), abaixo do poder estatístico calculado (precisava de 49) e com 6 desistências no grupo da rosca inclinada.
- **Achado:**
  - **Rosca Scott** (mais difícil com o cotovelo esticado, músculo alongado): a região **distal** do braço cresceu ~10% (espessura 2,70 → 2,94 cm).
  - **Rosca inclinada com halter** (banco 45°, mais difícil perto de 90° de cotovelo): nenhuma região cresceu de forma significativa.
  - Sem diferença estatística entre grupos.
- **Leitura:** o que conta é **onde o exercício fica mais pesado** (perfil de resistência), não só a postura. Na rosca inclinada com halter o ombro fica estendido, mas o pico de carga é no meio do movimento. Na Scott e na rosca no cabo por trás do corpo o pico é na posição alongada.
- **Uso na skill:** para bíceps, preferir **Scott com descida completa** ou **rosca no cabo com o braço atrás do corpo**. A rosca inclinada com halter continua válida, mas não é a "rosca alongada" por excelência.
- **Ref:** Zabaleta-Korta A et al. Regional Hypertrophy: The Effect of Exercises at Long and Short Muscle Lengths in Recreationally Trained Women. *J Hum Kinet*. 2023;88:259-270. [DOI:10.5114/jhk/163561](https://doi.org/10.5114/jhk/163561)

---

## 6b. ACSM Position Stand 2026 — treino resistido
- **Força:** forte. Currier BS et al. (incl. Schoenfeld, Phillips), *Med Sci Sports Exerc* 58(4):851-872, 2026 — revisão de 137 revisões sistemáticas, >30 mil participantes.
- **Confirmação independente:** a umbrella review de Bernárdez-Vázquez 2022 (14 meta-análises, 178 estudos, 4.784 participantes) chegou ao mesmo quadro: **≥10 séries/músculo/semana**, fase excêntrica importa, **evitar repetições muito lentas (≥10 s)**, BFR pode servir para alguns casos (ex.: lesão, carga baixa obrigatória), e ordem dos exercícios, horário do treino e tipo de periodização não mudam diretamente a hipertrofia. Ref: Bernárdez-Vázquez R et al. *Front Sports Act Living*. 2022;4:949021. [DOI:10.3389/fspor.2022.949021](https://doi.org/10.3389/fspor.2022.949021)
- **Hipertrofia:** melhora com ≥10 séries/músculo/semana e com sobrecarga excêntrica. Frequência, carga, falha, descanso, ordem, tempo sob tensão e periodização **não** mudam o resultado quando o volume é igual. Máquina × peso livre, mono × multiarticular e ROM: dados insuficientes no nível de revisão guarda-chuva (ver §6 e `selecao-exercicios.md` para os ECRs).
- **Força:** ≥80 % 1RM, ROM completa, 2–3 séries, exercício no início da sessão, ≥2 sessões/semana.
- **Uso:** piso de 10 séries/músculo/semana na `auditoria_treino.py`; escolha de exercício fica com os ECRs regionais de `selecao-exercicios.md`.

## 6c. Aquecimento e re-aquecimento no treino resistido
- **Força:** moderada a fraca. ECRs cruzados pequenos (12–40 homens treinados, 3×6 a 80 % 1RM, velocidade medida com transdutor), uma revisão narrativa e uma revisão sistemática de esporte coletivo. Faltam mulheres e desfechos de hipertrofia a longo prazo.
- **Aquecimento específico vale:** 2×6 a 40 % e 80 % da carga de trabalho aumentaram a velocidade nas primeiras repetições de agachamento e supino em relação a não aquecer (Ribeiro et al. 2021, *J Mens Health* 17(4):226-233, doi:10.31083/jomh.2021.069).
- **A última série precisa ser pesada:** só série leve (6 × 40 %) não basta. No agachamento, 6 × 80 % da carga foi a melhor opção; no supino, 40 % → 80 % foi a melhor (Ribeiro et al. 2020, *IJERPH* 17:6882).
- **Aquecimento geral (aeróbio) não soma:** 10 min de esteira + específico = só específico no supino e no agachamento (Neves et al. 2024, *Retos* 53:28-35). 20 min de bike antes do supino não aumentaram as repetições (Ushirooka et al. 2023, *J Trainol* 12:24-28). Pode usar 3–5 min se estiver frio ou se quiser, mas não é obrigatório.
- **Re-aquecimento:** 2 séries leves antes do agachamento que vem depois do supino aumentaram velocidade e potência (d ≈ 0,5–0,6). No supino depois do agachamento, o efeito foi pequeno (Neves et al. 2025, *Sports* 13:142, doi:10.3390/sports13050142).
- **Transição:** começar a parte principal em até ~3–10 min após o aquecimento. Depois de > 15 min parado, re-aquecer com 2 min de esforço curto e específico (Silva et al. 2018, *Sports Med* 48:2285, revisão sistemática; Silva et al. 2021, *JSCR*; ambos em esporte coletivo, transferência indireta).
- **Revisão narrativa:** a maioria dos estudos favorece aquecer, de preferência com carga mais alta e poucas repetições (Neves et al. 2021, IntechOpen, doi:10.5772/intechopen.96075). Um questionário mostra que ~95 % aquecem, mas só ~17 % re-aquecem (Neves et al. 2025, *Open Sports Sci J* 18); é só descritivo e não serve de evidência de eficácia.
- **Uso:** regra de `progressao.md` §5 e INFO de aquecimento na `auditoria_treino.py`.

## 6d. Tendinopatia de Aquiles — carga em vez de repouso

- **Força:** moderada. ECRs pequenos + network MA + guideline clínico (JOSPT 2024).
- **Achados:**
  - **Silbernagel 2007** (ECR, n=38): seguir treinando/correndo guiado por **modelo de monitoramento de dor** deu resultado igual a parar a atividade. Regras do modelo:
    1. Dor **durante** a atividade até **5/10** é aceitável (0–2 seguro, 3–5 aceitável, >5 alto risco).
    2. Dor/rigidez **depois** precisa voltar ao basal **até a manhã seguinte**.
    3. Dor/rigidez **não pode piorar de semana a semana**.
    - Ref: Silbernagel KG et al. *Am J Sports Med* 2007;35(6):897-906. [DOI:10.1177/0363546506298279](https://doi.org/10.1177/0363546506298279)
  - **Beyer 2015** (ECR, n=58, 12 sem, tendinopatia de porção média): **Heavy Slow Resistance (HSR)** = excêntrico de Alfredson em função, dor, espessura do tendão e neovascularização, mantido em 52 sem. Adesão maior no HSR (92% vs 78%). HSR: 3×/sem, 3 s subida + 3 s descida, carga progressiva de ~15RM até 6RM.
    - Ref: Beyer R et al. *Am J Sports Med* 2015;43(7):1704-1711. [DOI:10.1177/0363546515584760](https://doi.org/10.1177/0363546515584760)
  - **van der Vlist 2021** (network MA): sem diferença clinicamente relevante entre protocolos de carga (excêntrico, HSR, combinados). Certeza baixa. O que importa é **carregar progressivamente**, não o protocolo exato.
    - Ref: van der Vlist AC et al. *Br J Sports Med* 2021;55(5):249-256. [DOI:10.1136/bjsports-2019-101872](https://doi.org/10.1136/bjsports-2019-101872)
  - **Chimenti 2024** (CPG JOSPT): exercício de carga é a intervenção de primeira linha. Educação sobre dor e carga junto.
    - Ref: Chimenti RL et al. *J Orthop Sports Phys Ther* 2024;54(12):CPG1-CPG32. [DOI:10.2519/jospt.2024.0302](https://doi.org/10.2519/jospt.2024.0302)
- **Uso na skill (pessoa com tendinite no tornozelo/Aquiles):**
  - Não zerar panturrilha. Incluir elevação de panturrilha **sentada e em pé**, cadência 3 s/3 s, 3–4 séries, 2–3×/sem, subindo carga quando a dor obedecer às 3 regras acima.
  - **Insercional** (dor no ponto onde o tendão encosta no calcanhar): fazer a elevação **do chão**, sem deixar o calcanhar descer abaixo do degrau (dorsiflexão profunda comprime a inserção).
  - Trocas da tabela em `../biomecanica-comum.md` continuam valendo enquanto a dor passar de 5/10 ou piorar no dia seguinte.
  - Pedir para a pessoa anotar dor 0–10 durante e na manhã seguinte. Piorou 2 semanas seguidas → reduzir carga e indicar fisioterapeuta.
  - Fora do escopo: diagnóstico, dor aguda forte, inchaço/ruptura suspeita → encaminhar.

## 7. Cardio, Treino Concorrente e Longevidade

### 7.1 Treino concorrente (Schumann et al., 2022)
- **Força:** forte. Duas meta-análises atualizadas em *Sports Medicine* (43+ estudos).
- **Achado:**
  - Cardio combinado com musculação **não prejudica hipertrofia muscular global** (SMD ≈ -0.01) nem **força máxima** (SMD ≈ -0.06).
  - **Potência/força explosiva** sofre atenuação moderada (SMD ≈ -0.28), especialmente quando aeróbio e força ocorrem na mesma sessão.
  - Em nível celular/fibra, há pequeno efeito atenuador quando o volume/impacto aeróbio é alto.
  - Na mesma sessão a perda de força explosiva foi maior (p=0.043) do que com sessões separadas por ≥3 h. Modalidade (bike vs corrida), frequência, nível de treino e idade **não** moderaram o efeito nessa MA.
  - Wilson 2012 (MA mais antiga): **corrida** atrapalhou hipertrofia e força mais do que **bike** ([DOI:10.1519/JSC.0b013e31823a3e2d](https://doi.org/10.1519/JSC.0b013e31823a3e2d)). Schumann 2022 não reproduziu essa diferença, mas bike segue sendo a escolha de menor impacto articular.
  - Eddens 2018: na mesma sessão, **força antes do aeróbio** deu mais ganho de força de membros inferiores; hipertrofia igual ([DOI:10.1007/s40279-017-0784-1](https://doi.org/10.1007/s40279-017-0784-1)).
  - Petré 2021: em treinados, o concorrente atenuou ganho de 1RM de membros inferiores, principalmente com aeróbio e força na mesma sessão ([DOI:10.1007/s40279-021-01426-9](https://doi.org/10.1007/s40279-021-01426-9)).
- **Uso na skill:**
  - Para hipertrofia e força máxima, cardio moderado **não é inimigo**. Não cortar cardio por medo de "perder músculo".
  - Se for na mesma sessão: **musculação primeiro, cardio depois**. Se der, separar por **≥3–6 h** ou fazer em dias diferentes, principalmente para quem treina potência/salto ou é treinado avançado.
  - Priorizar baixo impacto (bike, caminhada inclinada, elíptico) e evitar HIIT de pernas antes de treino pesado de pernas.
- **Refs:**
  - Schumann M et al. Compatibility of Concurrent Aerobic and Strength Training for Skeletal Muscle Size and Function: An Updated Systematic Review and Meta-Analysis. *Sports Medicine*. 2022;52(3). [DOI:10.1007/s40279-021-01587-7](https://doi.org/10.1007/s40279-021-01587-7)
  - Schumann M et al. The Effects of Concurrent Aerobic and Strength Training on Muscle Fiber Hypertrophy: A Systematic Review and Meta-Analysis. *Sports Medicine*. 2022;52(10). [DOI:10.1007/s40279-022-01688-x](https://doi.org/10.1007/s40279-022-01688-x)

### 7.2 Distribuição Polarizada 80/20 & Zona 2 (Seiler, 2010)
- **Força:** moderada–forte. Consenso fisiológico em endurance.
- **Achado:** ~80% do volume abaixo do primeiro limiar ventilatório (Z2 no modelo de 5 zonas) constrói base mitocondrial e capilar com baixo estresse autonômico, enquanto ~20% em alta intensidade (Z4–Z5) maximiza adaptações centrais — evitando o "buraco negro" de fadiga crônica do excesso de Z3.
- **Ref:** Seiler S. What is best practice for training intensity and duration distribution in endurance athletes? *Int J Sports Physiol Perform*. 2010;5(3):276-291. [DOI:10.1123/ijspp.5.3.276](https://doi.org/10.1123/ijspp.5.3.276)

### 7.3 Protocolo Norueguês 4×4 e VO₂máx (Helgerud et al., 2007)
- **Força:** forte. ECR clássico comparando 4 intensidades/protocolos com trabalho igualado.
- **Achado:** 4×4 min a 90–95% $\text{FC}_{\text{máx}}$ (com 3 min ativos a 70% $\text{FC}_{\text{máx}}$) aumentou $\text{VO}_2\text{máx}$ em **+7.2%** e volume sistólico cardíaco em **~10%** em 8 semanas, superando contínuo moderado e limiar.
- **Ref:** Helgerud J et al. Aerobic high-intensity intervals improve VO2max more than moderate training. *Med Sci Sports Exerc*. 2007;39(4):665-671. [DOI:10.1249/mss.0b013e3180304570](https://doi.org/10.1249/mss.0b013e3180304570)

### 7.4 Aptidão Cardiorrespiratória e Mortalidade (Mandsager et al., 2018)
- **Força:** forte. Coorte retrospectiva com **122.007 pacientes** (*JAMA Network Open*).
- **Achado:** relação dose-resposta contínua e inversa entre $\text{VO}_2\text{máx}$ e mortalidade por todas as causas, **sem limite superior observado**; baixa aptidão cardiorrespiratória apresentou risco comparável ou superior a tabagismo, diabetes e doença arterial coronariana.
- **Ref:** Mandsager K et al. Association of Cardiorespiratory Fitness With Long-term Mortality Among Adults Undergoing Exercise Treadmill Testing. *JAMA Network Open*. 2018;1(6):e183605. [DOI:10.1001/jamanetworkopen.2018.3605](https://doi.org/10.1001/jamanetworkopen.2018.3605)

Protocolo prático completo: `references/treinos/cardio.md`.

---

## 8. Mobilidade

### 8.1 Aquecimento geral + Mobilidade dinâmica
- **Força:** moderada. Mobilidade dinâmica pré-treino > estática (integrada antes da rampa de *feeder sets* descrita em `§5.6`).
- **Uso na skill:** 5 min aeróbio leve + se o usuário tiver desvio postural específico (identificado em análise de foto), prescrever 2–3 exercícios corretivos de 1 min cada antes do dia que foca o grupo afetado.

---

## 9. Lacunas conhecidas / pendências

- Boutagy & McKean 2026 (frequência, meta-análise e reanálise) e Steele 2026 (9 vs 36 séries) ainda são preprints (conferido em dez/2026); conferir as versões revisadas quando saírem. Remmert (§1.7) **já foi publicado** em *Sports Medicine*.
- Revisão contínua da evidência sobre lengthened partials (parciais em amplitude alongada): até aqui ≈ ROM completa, não superior (§6.1).
- Protocolos pré-registrados no OSF ainda **sem resultado incorporado** (conferir publicação antes de citar):
  - ~~86v2h (2024)~~ **publicado** como Wolf 2025 *PeerJ* (§6.1): parcial alongada ≈ ROM completa.
  - mwzc4 (2021): série de 3 estudos sobre ROM, hipertrofia e força.
  - 4f62b (2025): sistemas avançados (rest-pause, drop set, cluster, sobrecarga excêntrica, VBT) vs séries tradicionais em treinados recreacionais. Sem resultado próprio ainda, mas o tema já tem a meta-análise Tsartsapakis 2026 (§5.7).
  - 4w92y (2026): mecanismos seletivos e dose-resposta da fadiga aguda (queda de força vs velocidade).
  - r958n (2023) é o protocolo das meta-regressões de volume já usadas em §1.1; j96e7 é o protocolo de Wolf 2023 (§6.1).
- Ranking de exercícios (`selecao-exercicios.md`): peito (supino ≈ crucifixo, Dell'Avanzi 2026) e bíceps (Scott distal × inclinada proximal, Kassiano 2025) já têm ensaio. Ainda faltam: costas (puxada vs remada; o NCT07360236 ainda nem começou a recrutar em dez/2026), deltoide posterior (crucifixo invertido vs remada; Jones 2025 é preprint) e abdômen (só dados agudos e um ECR clínico, Gluppe 2023).
- Recuperação (§10.2) e gasto (§11.2) são regras práticas derivadas, não fórmulas validadas. Calibrar pelo desempenho e pelo peso.
- Ensaios longitudinais com mulheres altamente treinadas ainda são minoria nas meta-regressões de volume (>20 séries/sem), exigindo acompanhamento individualizado por fadiga e recuperação.

---

## 10. Recuperação entre sessões do mesmo músculo

### 10.1 O que a evidência diz
- **Falha atrasa a recuperação.** Morán-Navarro et al. 2017 ([10.1007/s00421-017-3725-7](https://doi.org/10.1007/s00421-017-3725-7)): com o volume igualado, ir à falha atrasou a volta do desempenho em **24–48 h** a mais que parar com reps de sobra.
- **Síntese proteica** fica elevada por ~24–36 h em treinados, talvez até ~48 h ([MacDougall 1995](https://pubmed.ncbi.nlm.nih.gov/8563679/)). Por isso treinar o músculo a cada ~48–72 h aproveita melhor a semana.
- **Dano muscular cai com as semanas.** Damas et al. 2016 ([J Physiol](https://pubmed.ncbi.nlm.nih.gov/27219125/)): o dano é máximo nas primeiras sessões e mínimo na 10ª semana (efeito da carga repetida). Exercício novo ou volta de pausa pede mais folga.
- **Sexo:** não há evidência de que mulheres se recuperem mais rápido. A revisão de escopo de Amdi et al. 2025 ([10.1055/a-2563-9449](https://doi.org/10.1055/a-2563-9449)) achou diferenças pequenas ou nulas na fadiga entre os sexos.

### 10.2 Cálculo (regra prática, `scripts/treino_calc.py recuperacao`)

Horas até treinar o mesmo músculo de novo com desempenho cheio:

| Fator | Horas |
|---|---|
| RIR ≥ 2 | 24 (base) |
| RIR 1 | 36 (base) |
| Falha (RIR 0) | 48 (base) |
| > 10 séries do músculo na sessão | +24 |
| Ênfase excêntrica/alongada forte, ou exercício novo / volta de pausa | +24 |
| Teto | 96 |

Não é fórmula validada: são os achados acima somados. **Confirme pelo desempenho.** Se as reps com a mesma carga caírem na sessão seguinte do músculo, dê mais 24 h ou corte séries.

## 11. Gasto calórico do treino resistido

### 11.1 O que a evidência diz
- **Compendium 2024** (Herrmann et al., [10.1016/j.jshs.2023.10.010](https://doi.org/10.1016/j.jshs.2023.10.010); valores conferidos em [pacompendium.com](https://pacompendium.com/conditioning-exercise/)):

  | Código | Atividade | MET |
  |---|---|---|
  | 02050 | musculação vigorosa | 6,0 |
  | 02052 | agachamento/terra | 5,0 |
  | 02054 | vários exercícios, 8–15 reps | 3,5 |
  | 02055 | circuito/supersets | 5,8 |
  | 02056 | peso corporal, geral | 3,0 |
  | 02057 | peso corporal, alta intensidade | 6,5 |

- **A medida é imprecisa.** Mitchell et al. 2024 ([10.1007/s40279-024-02047-8](https://doi.org/10.1007/s40279-024-02047-8), revisão de escopo, 166 estudos): a calorimetria indireta subestima o gasto do treino resistido, porque a parte anaeróbia pode passar de 40%.
- **EPOC é pequeno.** O gasto extra depois da sessão é de dezenas de kcal, não de centenas. Não conte com ele.

### 11.2 Cálculo (`scripts/treino_calc.py gasto`)

- `kcal da sessão = MET × (TMB ÷ 24) × horas`.
  - Usar a TMB da própria pessoa (Mifflin) corrige o MET para mulheres e pessoas menores.
  - As horas são da sessão inteira, descansos incluídos.
- `kcal líquida = (MET − 1) × (TMB ÷ 24) × horas`. É o que somar a um TDEE calculado **sem** o treino.
- `TDEE = TMB × fator sem treino + média diária da kcal líquida`.
  - Fator sem treino: 1,2 para quem trabalha sentado; 1,3–1,4 para quem tem rotina ativa.
- Padrão do script: **3,5 MET**, conservador. Use 5–6 só em sessão densa, com descanso curto e compostos pesados.
- Exemplo: TMB 1.550, 4 sessões de 60 min a 3,5 MET dão ~161 kcal líquidas por sessão, ~92 kcal/dia de média.

A estimativa erra para os dois lados. A calibração pelo peso real (`nutricao/calculo-macros.md` §5) é quem decide.

---

## 12. Outras variáveis (ordem, cadência, livre vs máquina, unilateral, pausa no treino)

| Variável | O que a evidência mostra | Uso na skill |
|---|---|---|
| **Ordem dos exercícios** | Hipertrofia igual seja qual for a ordem (ES = 0,03). A força cresce mais no exercício feito **primeiro** (Nunes 2021, meta-análise; [DOI:10.1080/17461391.2020.1733672](https://doi.org/10.1080/17461391.2020.1733672)) | Pôr no início da sessão o que é **prioridade**: o músculo atrasado ou o levantamento que se quer forte |
| **Cadência / tempo da repetição** | De ~0,5 a 8 s por repetição a hipertrofia é parecida; **muito lento (>10 s) é pior** (Schoenfeld 2015, meta-análise; [DOI:10.1007/s40279-015-0304-0](https://doi.org/10.1007/s40279-015-0304-0)) | Subida rápida e controlada, descida de ~2–3 s. Não usar "superlento" para crescer |
| **Peso livre vs máquina** | Hipertrofia igual (SMD −0,06; 13 estudos, 1.016 pessoas). A força é **específica**: cresce mais no tipo de equipamento treinado (Haugen 2023; [DOI:10.1186/s13102-023-00713-4](https://doi.org/10.1186/s13102-023-00713-4)) | Escolher pelo conforto, pela segurança e pelo equipamento disponível. Máquina vale igual para crescer |
| **Unilateral vs bilateral** | Sem diferença de hipertrofia (9 estudos, IC amplo). A força segue a especificidade (Sports Med 2025; [DOI:10.1007/s40279-024-02169-z](https://doi.org/10.1007/s40279-024-02169-z)) | Unilateral para corrigir assimetria, para lesão ou quando falta carga; bilateral para progredir carga |
| **Sistemas avançados** | Ver §5.7: hipertrofia igual, economizam tempo | Usar quando o tempo for curto |
| **Pausa no treino (férias, doença)** | Os mionúcleos ganhos ficam após o destreino, mas no ECR de Cumming 2024 isso **não acelerou** o reganho ([DOI:10.1113/JP285675](https://doi.org/10.1113/JP285675)). Na prática, o ganho não some todo em semanas de pausa | Ao voltar, retomar com ~50–70% do volume e 3–4 RIR na 1ª semana, depois voltar ao plano. Pausa de 1–2 semanas dispensa deload extra |

---

## Como usar este arquivo

1. Volume semanal por grupo: **Pelland 2026 §1.1 manda.** Nunca prescrever abaixo de 10 ou acima de 25 sem motivo.
2. RIR / proximidade: **1–3 RIR default**, Robinson §2.1.
3. Descanso: **3 min em composto pesado**, Schoenfeld §3.1.
4. Rep range: **livre de 6–30 reps**, Schoenfeld §4.1 — escolher pela ferramenta mecânica, não por mito.
5. Se o usuário perguntar "por que 12 séries?", resposta é "Pelland 2026 situa o retorno marginal já em declive aqui, e 12 séries deixa margem para subir sem sair da zona bem-estudada". Referência citada.
