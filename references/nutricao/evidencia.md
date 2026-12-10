# Evidência — Nutrição

Material de pesquisa para os números que a skill coloca no plano. Cada seção cita o estudo, resume o achado útil, e marca força da evidência (**forte** / **moderada** / **fraca**) com base em desenho (ECR, meta-análise, revisão narrativa) e consistência.

Convenção interna: quando a skill escreve "proteína 1.8–2.4 g/kg", a faixa vem **daqui**, não de palpite. Se o cálculo em `scripts/macros.py` divergir, este arquivo é fonte da verdade — ajustar script.

---

## 1. Proteína — ingestão para hipertrofia

### 1.1 Teto para ganho de massa magra (Morton et al., 2018 — base clássica)
- **Força:** forte. Meta-análise sistemática com 49 estudos, 1863 participantes, publicada em *British Journal of Sports Medicine*.
- **Achado:** breakpoint de ~**1.62 g/kg/dia** (IC 95%: 1.03–2.2) acima do qual o ganho adicional de massa magra via proteína é marginal em adultos treinando resistido.
- **Uso na skill:** piso prático é 1.6 g/kg/dia para hipertrofia em superávit; teto superior fica em 2.2 g/kg/dia salvo cenário específico (cutting agressivo — ver 1.3).
- **Ref:** Morton RW, Murphy KT, McKellar SR, et al. A systematic review, meta-analysis and meta-regression of the effect of protein supplementation on resistance training-induced gains in muscle mass and strength in healthy adults. *Br J Sports Med*. 2018;52(6):376-384. [DOI:10.1136/bjsports-2017-097608](https://doi.org/10.1136/bjsports-2017-097608)

### 1.2 Dose-resposta de proteína (Steele et al., 2026 — atualização mais ampla)
- **Força:** moderada no tamanho da base, **baixa a muito baixa** na certeza (GRADE). Revisão sistemática com meta-análise de dose-resposta bayesiana (média de modelos): 119 estudos, 95 com dados (254 braços, 4.931 pessoas), busca até set/2026. A maioria dos ensaios tinha algum ou alto risco de viés. **Preprint.** Nunes (autor da análise que a skill citava antes) é coautor.
- **Achado:**
  - Associação positiva **modesta** entre proteína e massa magra/tamanho muscular/força, maior quando há treino resistido.
  - Nenhum contraste entre doses foi conclusivamente relevante: mudar a ingestão em ±0,2–0,5 g/kg/dia foi **praticamente equivalente**.
  - Não deu para achar uma dose "ótima". Pouco dado nas pontas: só 2 % dos braços abaixo de 0,8 g/kg e 8,3 % acima de 2,2 g/kg.
- **Uso na skill:** manter 1,6 g/kg como piso prático (§1.1) e até 2,2 g/kg como faixa normal. Mirar mais alto é razoável, mas o ganho é incerto: **não brigar por decimais**. Se a pessoa está bem abaixo de 1,6, corrigir isso vale mais que qualquer ajuste fino acima.
- **Ref:** Steele J, Nunes JP, Moore DR, Lees M, Roxburgh B, Viloria Medina J, Phillips SM. Protein intake and changes in whole-body lean/fat-free mass, measures of muscle size or mass, strength, and physical function in healthy adults: an updated systematic review and Bayesian model averaged dose-response meta-analysis. *SportRxiv* preprint, 2026. [DOI:10.51224/sportrxiv.1166](https://doi.org/10.51224/sportrxiv.1166)

### 1.3 Proteína em déficit agressivo
- **Força:** moderada. Revisão narrativa 2025 sintetizando ECRs anteriores (Longland 2016, Helms 2014, Mettler 2010).
- **Achado:** em déficit >25% com treino resistido, faixas de **2.2–3.1 g/kg/dia** (sobre FFM ou peso corporal, dependendo da fonte) protegem massa magra melhor do que 1.6–2.0 g/kg. Debate aberto: artigo em *Journal of Cachexia* 2025 argumenta que a disponibilidade energética total pode importar mais do que a proteína isoladamente — i.e., se o déficit é muito grande, nenhuma dose de proteína "salva" sem RT presente.
- **Uso na skill:** para cutting agressivo (>20% déficit) por janela curta, subir proteína para **2.4–2.8 g/kg/dia** de peso corporal e **nunca sem treino resistido em paralelo**. Acima de 3.0 g/kg sem benefício documentado — mais custo culinário do que ganho mecânico.
- **Atualização (Refalo, Trexler & Helms 2025):** meta-regressão de 29 estudos com pessoas não obesas, em restrição calórica e com ≥3 meses de treino resistido. Probabilidade de 97 % de relação linear positiva: cada +1 g/kg/dia de proteína ≈ menos perda (ou mais ganho) de massa livre de gordura (b = 0,07 por g/kg de peso, HDI −0,01 a 0,14; b = 0,06 por g/kg de MLG, HDI 0,01 a 0,12). Mas ir de 0,8 para 3,2 g/kg dá só diferença **pequena**. A relação é mais forte quando a proteína é contada por kg de MLG, em intervenções de >4 semanas, em homens e com % de gordura mais baixo. Os próprios autores chamam de exploratório (heterogeneidade alta) e dizem que um estímulo de treino forte provavelmente pesa mais que a proteína. Ref: Refalo MC, Trexler ET, Helms ER. Effect of Dietary Protein on Fat-Free Mass in Energy Restricted, Resistance-Trained Individuals: An Updated Systematic Review With Meta-Regression. *Strength Cond J*. 2025. [DOI:10.1519/SSC.0000000000000888](https://doi.org/10.1519/SSC.0000000000000888)
- **Refs:** [Preserving Fat-Free Mass During Weight Loss — drdidwal.com (síntese 2025)](https://drdidwal.com/preserving-fat-free-mass-during-weight-loss-the-synergistic-role-of-resistance-exercise-and-nutrition); checar primária Helms AR et al. *Int J Sport Nutr Exerc Metab*. 2014;24(2):127-138 [DOI:10.1123/ijsnem.2013-0054](https://doi.org/10.1123/ijsnem.2013-0054).

### 1.4 Distribuição de proteína em refeições e "teto por refeição"
- **Força:** moderada–forte. Dose-resposta Schoenfeld & Aragon (2018) + ensaio isotópico com 100g de proteína de Trommelen et al. (2023).
- **Achado:**
  - Repartir proteína em **3–4 refeições de ~0.4 g/kg** facilita aderência, saciedade e cobertura do limiar de leucina.
  - **Atualização importante (Trommelen et al., 2023):** doses grandes em uma única refeição (até 100g) **não são "desperdiçadas"** — produzem resposta anabólica sustentada por >12 horas *in vivo*. Portanto, refeições maiores (ex.: 2 refeições/dia ou jantar reforçado) funcionam bem se baterem o total diário.
- **Uso na skill:** preferir 3–4 refeições para conforto digestivo e saciedade, sem neurose caso o usuário prefira 2 refeições maiores ou precise concentrar proteína em uma janela menor.
- **Refs:**
  - Schoenfeld BJ, Aragon AA. *J Int Soc Sports Nutr*. 2018;15:10. [DOI:10.1186/s12970-018-0215-1](https://doi.org/10.1186/s12970-018-0215-1)
  - Trommelen J et al. The anabolic response to protein ingestion during recovery from exercise has no upper limit in magnitude and duration in vivo in humans. *Cell Reports Medicine*. 2023;4(12):101324. [DOI:10.1016/j.xcrm.2023.101324](https://doi.org/10.1016/j.xcrm.2023.101324)

### 1.5 Soja e isoflavonas — não é "estrogênica" na prática
- **Força:** forte (certeza alta a moderada). Revisão sistemática com meta-análise de 40 ECRs, 3.285 mulheres pós-menopausa, mediana de 75 mg/dia de isoflavonas por 24 semanas.
- **Achado:** sem efeito sobre espessura do endométrio, índice de maturação vaginal, FSH ou estradiol.
- **Uso na skill:** soja, tofu e proteína de soja são fontes normais de proteína para qualquer sexo. Com ≥1,6 g/kg, soja = whey para hipertrofia (`diretriz-abne-2025.md`). Não restringir soja por medo de "hormônio".
- **Ref:** Viscardi G et al. Effect of Soy Isoflavones on Measures of Estrogenicity: A Systematic Review and Meta-Analysis of Randomized Controlled Trials. *Adv Nutr*. 2025;16:100327. [DOI:10.1016/j.advnut.2024.100327](https://doi.org/10.1016/j.advnut.2024.100327)

---

## 2. Déficit calórico — taxa segura para preservar massa magra

### 2.1 Taxa recomendada (Refalo et al., meta-regressão de resistidos)
- **Força:** moderada. Meta-regressão de populações treinando resistido em déficit.
- **Achado:** déficits maiores produzem **maior perda de FFM**; recomendação derivada é **≤0.5% do peso corporal por semana** para minimizar essa perda em quem quer manter massa magra. Déficit >500 kcal/dia correlaciona com perda significativa de FFM mesmo com RT.
- **Uso na skill:** padrão de cutting = **15–20% abaixo do TDEE** (equivale a ~0.4–0.6% do peso/semana para a maioria). Acima de 25% só com justificativa (prazo, competição) e por janela ≤4 semanas com re-feeds semanais.
- **Fonte primária do corte de ~500 kcal (Murphy & Koehler, 2022):** meta-análise + meta-regressão de ECRs com treino resistido em déficit por ≥3 semanas. Massa magra ganhou menos em déficit vs sem déficit (ES −0,57, p=0,02); **força não** (ES −0,31, p=0,28). A meta-regressão situa em **~500 kcal/dia** o déficit que zera o ganho de massa magra. Para recomposição: déficit pequeno (bem abaixo de 500 kcal) ou manutenção; para preservar massa magra perdendo peso: não passar de 500 kcal/dia. Força estável não prova que a massa magra está sendo preservada.
  - Ref: Murphy C, Koehler K. Energy deficiency impairs resistance training gains in lean mass but not strength: A meta-analysis and meta-regression. *Scand J Med Sci Sports*. 2022;32(1):125-137. [DOI:10.1111/sms.14075](https://doi.org/10.1111/sms.14075)
- **Ref (síntese):** [Rapid Weight Loss, Minimal Muscle Loss? — Biolayne](https://biolayne.com/reps/issue-44/rapid-weight-loss-minimal-muscle-loss-putting-exercise-to-the-test/). Buscar o paper primário Refalo MC et al. 2024/2025 em *Sports Medicine* antes de citar como autoritativo definitivo.

### 2.2 Exercício resistido em déficit profundo (Xie et al. 2025, network MA)
- **Força:** forte. Network meta-análise de 62 ECRs, publicada 2025.
- **Achado:** restrição calórica **sem** treino perde em média **-1.66 kg (IC 95%: -3.12 a -0.19) de massa magra**; adicionar RT reduz essa perda significativamente. Em VLED (≤800 kcal/dia), adicionar exercício preserva **~0.83 kg** de FFM vs. dieta sozinha.
- **Uso na skill:** nenhum protocolo de cutting sem treino resistido 3× semana no mínimo. Déficit sem RT é regressão nas métricas que importam.
- **Ref:** [Xie et al., Frontiers in Endocrinology 2025](https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2025.1725500/full); VLED meta em [Frontiers in Nutrition 2025](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2025.1579024/pdf).

### 2.3 Terapia incretínica (GLP-1) e massa magra — contexto moderno
- **Força:** moderada. Meta-análise 2026 (publicação antecipada), 2026 em *Diabetes, Obesity and Metabolism*.
- **Achado:** usuários de GLP-1 perdem ~**26%** do peso total como massa magra sem RT; com **RT + estilo de vida**, cai para **17.5% (IC 95%: 14.2–20.8)** — perfil composicional mais favorável.
- **Uso na skill:** se o usuário está em semaglutida/tirzepatida, **proteína acima de 2.0 g/kg + RT 3–4× semana + 30–45 min pé/dia** são não-negociáveis. Sem isso, o emagrecimento vem roubando pernas e braços.
- **Limite da evidência:** revisão de escopo de 129 ECRs com liraglutida, semaglutida e tirzepatida: só 36 coletaram dados de dieta e só 10 relataram o que os participantes comeram, quase sempre com uma refeição de teste única. Não há base de ensaio clínico para dizer quanta proteína o usuário de GLP-1 come de fato; a recomendação acima vem de extrapolação. Na prática, registre a ingestão real (o apetite cai muito) em vez de supor que o plano está sendo cumprido. Ref: Babazadeh D, Wyatt S, Steinberg FM. *Adv Nutr*. 2025;16:100491. [DOI:10.1016/j.advnut.2025.100491](https://doi.org/10.1016/j.advnut.2025.100491)
- **Ref:** Eisa AF et al. Lean Mass Changes With Incretin Therapy Versus Lifestyle Intervention. *Diabetes Obes Metab*. 2026. [DOI:10.1111/dom.70666](https://doi.org/10.1111/dom.70666)

---

## 3. Gordura dietética — piso

### 3.1 Piso funcional (consistente em múltiplas revisões)
- **Força:** moderada. Base é integração de ECRs sobre testosterona, saciedade, lipossolúveis.
- **Achado:** **≥0.8 g/kg/dia** de gordura preserva perfil hormonal em homens treinando resistido; abaixo de 20% das calorias totais, risco de queda de T livre e saciedade degradada. Em mulheres, piso similar, com atenção extra em déficit (amenorreia hipotalâmica abaixo de disponibilidade energética ~30 kcal/kg FFM/dia).
- **Uso na skill:** piso de gordura = **max(0.8 g/kg, 20% kcal alvo)**. Carbo é o resto.

---

## 4. Carboidrato — timing e distribuição

### 4.1 Timing peri-treino
- **Força:** moderada. ISSN position stand on nutrient timing (Kerksick 2017, atualizado).
- **Achado:** em quem treina ≥2× dia ou tem ≤8h entre sessões, consumo pós-treino de carbo (0.8–1.2 g/kg) acelera reposição de glicogênio. Em treino único diário com dieta balanceada, o "janela anabólica" é marginal.
- **Uso na skill:** para treino único diário, não forçar refeição pós-treino específica. Para múltiplas sessões ou atleta em cutting, concentrar carbo pré/pós-treino.
- **Ref:** Kerksick CM et al. ISSN exercise & sports nutrition review update: research & recommendations. *J Int Soc Sports Nutr*. 2018;15:38. [DOI:10.1186/s12970-018-0242-y](https://doi.org/10.1186/s12970-018-0242-y)

---

## 5. Hidratação

### 5.1 Baseline
- **Força:** moderada. ACSM position stand + EFSA.
- **Achado:** **30–35 ml/kg/dia** como baseline; adicionar **500–750 ml por hora de treino** em clima quente ou sessão intensa. Urina amarelo-pálido é indicador prático suficiente.
- **Uso na skill:** meta diária = peso × 35 ml como padrão; peso × 40–45 ml em dias de treino ou calor.

---

## 6. Achatamento do pico de glicemia (pós-prandial)

### 6.1 Ordem dos alimentos na refeição (Shukla et al., 2015)
- **Força:** moderada–forte. Ensaio clínico cruzado publicado em *Diabetes Care*.
- **Achado:** consumir **vegetais/fibras e proteínas antes dos carboidratos** (em vez de carboidratos primeiro) reduziu significativamente as excursões pós-prandiais de glicose (até ~29–37% nos picos iniciais) e de insulina.
- **Uso na skill:** nas refeições principais (almoço/jantar), orientar começar pela **salada/legumes + proteína** e deixar arroz/batata/massa por último — zero custo e zero alteração de macros.
- **Ref:** Shukla AP, Iliescu RG, Thomas CE, Aronne LJ. Food Order Has a Significant Impact on Postprandial Glucose and Insulin Levels. *Diabetes Care*. 2015;38(7):e98-e99. [DOI:10.2337/dc15-0429](https://doi.org/10.2337/dc15-0429)

### 6.2 Ácido acético / vinagre pré-refeição (Östman et al., 2005)
- **Força:** moderada. Ensaio clínico controlado em adultos saudáveis (*Eur J Clin Nutr*).
- **Achado:** suplementação com vinagre (ácido acético) junto a refeição rica em carboidrato reduziu respostas pós-prandiais de glicose e insulina e aumentou a saciedade de forma dose-dependente.
- **Uso na skill:** usar 1 colher de sopa (10–15 ml) de vinagre (maçã/álcool/vinho) temperando a salada antes da refeição quando o prato tiver mais carboidrato.
- **Ref:** Östman E, Granfeldt Y, Persson L, Björck I. Vinegar supplementation lowers glucose and insulin responses and increases satiety after a bread meal in healthy subjects. *Eur J Clin Nutr*. 2005;59(9):983-988. [DOI:10.1038/sj.ejcn.1602197](https://doi.org/10.1038/sj.ejcn.1602197)

### 6.3 Caminhada leve pós-refeição (Reynolds et al., 2016; Buffey et al., 2022)
- **Força:** forte. ECR cruzado (*Diabetologia*) + meta-análise em *Sports Medicine* (2022).
- **Achado:** caminhar leve por **10–15 min logo após as refeições** reduz a glicemia pós-prandial mais do que caminhar em horário aleatório; interromper tempo sentado com caminhadas leves curtas atenua significativamente glicose e insulina pós-prandiais.
- **Uso na skill:** recomendar **10 min de caminhada leve após o almoço ou jantar** (ou levantar e caminhar 2–5 min a cada hora sentado) — ajuda no controle glicêmico e no NEAT sem fadiga.
- **Refs:**
  - Reynolds AN et al. Advice to walk after meals is more effective for lowering postprandial glycaemia in type 2 diabetes mellitus than advice that does not specify timing. *Diabetologia*. 2016;59:2572-2578. [DOI:10.1007/s00125-016-4085-2](https://doi.org/10.1007/s00125-016-4085-2)
  - Buffey AJ et al. The Acute Effects of Interrupting Prolonged Sitting Time in Adults with Standing and Light-Intensity Walking on Biomarkers of Cardiometabolic Health in Adults. *Sports Medicine*. 2022;52(8):1765-1787. [DOI:10.1007/s40279-022-01649-4](https://doi.org/10.1007/s40279-022-01649-4)

---

## 7. Estratégias de saciedade (controle da fome sem sofrimento)

### 7.1 Proteína alta por refeição (Leidy et al., 2015)
- **Força:** forte. Revisão em *American Journal of Clinical Nutrition*.
- **Achado:** dietas ricas em proteína (~25–30 g por refeição; 1,2–1,6+ g/kg/dia) reduzem grelina (hormônio da fome), elevam GLP-1 e PYY (hormônios de saciedade) e melhoram o controle de apetite ao longo do dia.
- **Uso na skill:** garantir **≥25–30 g de proteína** em cada refeição principal, especialmente no café da manhã e no lanche da tarde para evitar compulsão noturna.
- **Ref:** Leidy HJ et al. The role of protein in weight loss and maintenance. *Am J Clin Nutr*. 2015;101(6):1320S-1329S. [DOI:10.3945/ajcn.114.084038](https://doi.org/10.3945/ajcn.114.084038)

### 7.2 Índice de Saciedade e densidade energética (Holt et al., 1995)
- **Força:** moderada–forte. Estudo clássico de *Satiety Index* (*Eur J Clin Nutr*, PMID: 7498104).
- **Achado:** alimentos ricos em água, fibra e proteína (ex.: **batata inglesa cozida**, peixes, ovos, aveia, maçã/laranja) produzem até 2–3× mais saciedade por caloria do que alimentos densos/refinados.
- **Uso na skill:** em cutting (fome alta), priorizar **batata inglesa cozida, frutas inteiras com casca, ovos, carnes magras e vegetais volumosos**; em quem não aguenta volume (dificuldade para comer), fazer o inverso: reduzir volume sólido e usar gorduras/líquidos (azeite, pasta de amendoim, whey).
- **Ref:** Holt SH, Miller JC, Petocz P, Farmakalidis E. A satiety index of common foods. *Eur J Clin Nutr*. 1995;49(9):675-690. (PMID: 7498104)

### 7.3 Fibras viscosas/solúveis (Wanders et al., 2011)
- **Força:** forte. Revisão sistemática em *Obesity Reviews*.
- **Achado:** fibras dietéticas — especialmente as **viscosas/solúveis** (aveia, chia, linhaça, psyllium, feijão, maçã) — retardam o esvaziamento gástrico, reduzem apetite subjetivo e diminuem a ingestão energética espontânea, além de evitar quedas rápidas de glicose que disparam fome.
- **Uso na skill:** mirar **14 g de fibra por 1.000 kcal** (~25–35 g/dia) com frutas inteiras, aveia, legumes ou 5–10 g de chia/psyllium se houver fome entre refeições.
- **Ref:** Wanders AJ et al. Effects of dietary fibre on subjective appetite, energy intake and body weight: a systematic review of randomized controlled trials. *Obes Rev*. 2011;12(9):724-739. [DOI:10.1111/j.1467-789X.2011.00895.x](https://doi.org/10.1111/j.1467-789X.2011.00895.x)

---

## 8. Sono e recuperação metabólica em dieta

### 8.1 Restrição de sono em déficit calórico (Nedeltcheva et al., 2010)
- **Força:** forte. Ensaio clínico cruzado randomizado e controlado (*Annals of Internal Medicine*).
- **Achado:** em déficit calórico controlado, dormir **5,5 h vs. 8,5 h/noite** por 14 dias reduziu a perda de gordura corporal em **55%** (0,6 kg vs. 1,4 kg) e aumentou a perda de **massa livre de gordura em 60%** (2,4 kg vs. 1,5 kg), além de elevar grelina e fome subjetiva.
- **Uso na skill:**
  - Meta padrão de sono: **7–9 h/noite** (piso prático: ≥7 h).
  - **Regra de ouro em cutting:** se o sono cair abaixo de **6,5 h/noite** por ≥3 dias seguidos (ou $\text{FC}_{\text{repouso}}$ subir +5 bpm), **não cortar mais calorias** — priorizar ajuste de sono/recuperação primeiro.
- **Ref:** Nedeltcheva AV et al. Insufficient sleep undermines dietary efforts to reduce adiposity. *Ann Intern Med*. 2010;153(7):435-441. [DOI:10.7326/0003-4819-153-7-201010050-00006](https://doi.org/10.7326/0003-4819-153-7-201010050-00006)

### 8.2 Uma noite sem dormir e síntese proteica (Lamon et al., 2021)
- **Força:** baixa–moderada. ECR cruzado pequeno (n=13, 7 homens e 6 mulheres), desfecho agudo.
- **Achado:** uma noite de privação total de sono reduziu a **síntese proteica muscular pós-refeição em 18%**, subiu o **cortisol 21%** e baixou a **testosterona 24%** no dia seguinte. Marcadores de degradação muscular não mudaram.
- **Uso na skill:**
  - Mecanismo que ajuda a explicar §8.1: sono ruim deixa o músculo "resistente" à proteína.
  - Depois de noite muito ruim: manter a proteína do dia, não compensar com volume extra e preferir sessão mais leve (`2–3 RIR`).
  - É efeito agudo de privação **total**. Não extrapolar números para uma noite de 6 h.
- **Ref:** Lamon S et al. The effect of acute sleep deprivation on skeletal muscle protein synthesis and the hormonal environment. *Physiol Rep*. 2021;9(1):e14660. [DOI:10.14814/phy2.14660](https://doi.org/10.14814/phy2.14660)

---

## 9. Refeed e Diet Break em cutting prolongado

### 9.1 Refeeds de carboidrato e descanso de dieta (Campbell et al., 2020; Byrne et al., 2018)
- **Força:** moderada–forte. ECRs controlados em indivíduos treinados (*JFMK*) e obesos (estudo MATADOR, *Int J Obes*).
- **Achado:**
  - **Campbell et al. (2020):** em indivíduos treinados em déficit, **2 dias consecutivos de refeed de carboidrato em manutenção** (5 dias déficit + 2 dias manutenção) preservaram melhor massa livre de gordura e taxa metabólica de repouso vs. déficit contínuo.
  - **Byrne et al. (2018 — MATADOR):** ciclos intermitentes em manutenção aumentaram eficiência de perda de gordura e atenuaram adaptação metabólica vs. restrição contínua.
- **Uso na skill:**
  - Em cutting de 8–12+ semanas com déficit de 15–20%: se surgir queda de performance no treino, fome persistente ou platô após 4–6 semanas, aplicar **2 dias de refeed em TDEE** (subindo carboidratos, mantendo proteína e gordura) ou **1 semana de diet break em manutenção** antes de cortar mais calorias.
- **Refs:**
  - Campbell BI et al. Intermittent Energy Restriction Attenuates the Loss of Fat Free Mass in Resistance Trained Individuals. A Randomized Controlled Trial. *J Funct Morphol Kinesiol*. 2020;5(1):19. [DOI:10.3390/jfmk5010019](https://doi.org/10.3390/jfmk5010019)
  - Byrne NM et al. Intermittent energy restriction improves weight loss efficiency in obese men: the MATADOR study. *Int J Obes (Lond)*. 2018;42(2):129-138. [DOI:10.1038/ijo.2017.206](https://doi.org/10.1038/ijo.2017.206)

---

## 10. Índice glicêmico vs carga glicêmica — como achar o "pico"

### 10.1 Tabelas internacionais de IG/CG (Atkinson, Brand-Miller et al., 2021)
- **Força:** forte como dado de referência (revisão sistemática, >4.000 itens, ~2.100 medidos pelo método ISO 26642:2010).
- **Achado:**
  - **IG** compara a curva de glicose de 50 g de carboidrato disponível do alimento com a de glicose pura. Ele diz *quão rápido* o carboidrato chega.
  - **CG = IG × g de carboidrato da porção ÷ 100**. Ela diz *quanto* pico a porção real causa. Baixa ≤10, média 11–19, alta ≥20.
  - Melancia tem IG alto mas CG baixa por porção. Uma porção grande de arroz branco tem IG e CG altos.
- **Uso na skill:**
  - Para reduzir pico glicêmico, mexer primeiro na **porção** (CG), depois no tipo de carboidrato (IG).
  - Trocas práticas de CG menor: arroz branco → arroz + feijão no mesmo prato; pão branco → pão integral/fermentação natural; batata inglesa → batata-doce ou mandioca em porção controlada; suco → fruta inteira.
  - IG muda com preparo: cozimento longo, purê e fruta muito madura sobem o IG; amido resfriado (arroz/batata cozidos e esfriados) e acidez (vinagre, limão) baixam.
- **Ref:** Atkinson FS, Brand-Miller JC, Foster-Powell K, Buyken AE, Goletzke J. International tables of glycemic index and glycemic load values 2021: a systematic review. *Am J Clin Nutr*. 2021;114(5):1625-1632. [DOI:10.1093/ajcn/nqab233](https://doi.org/10.1093/ajcn/nqab233)

### 10.2 Qualidade do carboidrato e desfechos duros (Reynolds et al., 2019)
- **Força:** moderada para fibra; baixa–muito baixa para IG/CG como preditores de desfecho.
- **Achado:** meta-análise de coortes e ECRs (*Lancet*, encomendada pela OMS). Maior redução de mortalidade, doença cardiovascular, diabetes tipo 2 e câncer colorretal com **25–29 g/dia de fibra**, com benefício adicional acima disso. Grãos integrais na mesma direção. IG/CG baixos tiveram associação fraca com desfechos duros.
- **Uso na skill:**
  - Meta padrão de **≥25 g de fibra/dia** (feijão, legumes, verduras, fruta com casca, aveia, integrais).
  - IG/CG servem para **conforto e saciedade** (menos pico e queda, menos fome reativa). Não vender como "previne doença" sozinho; o que tem evidência mais forte é a fibra.
- **Ref:** Reynolds A, Mann J, Cummings J, et al. Carbohydrate quality and human health: a series of systematic reviews and meta-analyses. *Lancet*. 2019;393(10170):434-445. [DOI:10.1016/S0140-6736(18)31809-9](https://doi.org/10.1016/S0140-6736(18)31809-9)

### 10.3 Ordem prática para montar o prato de menor pico (síntese §6 + §10)
1. Começar por salada/legumes (fibra) e proteína; carboidrato por último (Shukla 2015, §6).
2. Carboidrato em porção de CG média, de preferência junto com feijão.
3. Vinagre ou limão na salada (Östman 2005, §6).
4. Caminhada de 10–15 min depois da refeição principal (Reynolds 2016 / Buffey 2022, §6).

---

## 11. Densidade energética, volume e "comida demais"

### 11.1 Densidade energética e saciedade (Rolls)
- **Força:** moderada (ECRs de laboratório consistentes e alguns ECRs de longo prazo; efeito em vida livre menor).
- **Achado:** kcal/g é determinada principalmente pela **água** do alimento. Pessoas tendem a comer um **peso de comida** parecido entre refeições. Primeiro prato de baixa densidade (sopa, salada, fruta) reduz o total ingerido na refeição.
- **Uso na skill — nos dois sentidos:**
  - **Cutting com fome:** subir volume com alimentos de baixa densidade (legumes, salada, fruta, sopa) para a mesma kcal.
  - **Usuário relata que é "comida demais" e não consegue comer o plano** (queixa comum em recomposição e bulking): fazer o **contrário**. Manter a proteína e reduzir o volume:
    1. Cortar primeiro o volume de carboidrato e gordura (arroz, pão, oleaginosas em excesso). **Não cortar proteína** se o objetivo é hipertrofia.
    2. Trocar parte da proteína sólida por formas densas ou líquidas: whey em água, claras, iogurte proteico, atum/frango desfiado em sanduíche.
    3. Menos itens por refeição (2–4 componentes) e porções que caibam num prato só.
    4. Conferir o plano pelo **peso total de comida por refeição**, não só pelos macros.
- **Refs:**
  - Rolls BJ. The relationship between dietary energy density and energy intake. *Physiol Behav*. 2009;97(5):609-615. [DOI:10.1016/j.physbeh.2009.03.011](https://doi.org/10.1016/j.physbeh.2009.03.011) — [PubMed 19303887](https://pubmed.ncbi.nlm.nih.gov/19303887/)
  - Rolls BJ. Dietary energy density: applying behavioural science to weight management. *Nutr Bull*. 2017;42(3):246-253. [PMC5687574](https://pmc.ncbi.nlm.nih.gov/articles/PMC5687574)

---

## 12. Tamanho do superávit para hipertrofia

### 12.1 Off-season / ganho de massa (Iraki, Fitschen, Espinar & Helms, 2019)
- **Força:** moderada (revisão narrativa baseada em ECRs e estudos de caso em atletas treinados).
- **Achado:**
  - Superávit de **~10–20% acima da manutenção** para iniciantes/intermediários, mirando ganho de **0,25–0,5% do peso corporal por semana**. Avançados devem ser mais conservadores (pontas mais baixas).
  - Em treinados, superávit menor (~+200–300 kcal) tende a dar ganho de massa magra parecido com menos gordura que +500 kcal ou mais.
  - Proteína de **1,6–2,2 g/kg/dia**; gordura 0,5–1,5 g/kg; o restante em carboidrato conforme volume de treino.
- **Uso na skill:**
  - Recomposição / ganho limpo: começar em manutenção a +10%, proteína alta (até ~2,2–2,4 g/kg de peso atual em quem tem gordura alta e treina pesado), e ajustar pela tendência de peso de 2–4 semanas.
  - Se o usuário não consegue comer o plano, preferir superávit pequeno com proteína preservada a forçar volume (ver §11.1).
- **Ref:** Iraki J, Fitschen P, Espinar S, Helms E. Nutrition Recommendations for Bodybuilders in the Off-Season: A Narrative Review. *Sports (Basel)*. 2019;7(7):154. [DOI:10.3390/sports7070154](https://doi.org/10.3390/sports7070154)

---

## 13. Proteína antes de dormir

### 13.1 Snijders et al., 2015 e revisões posteriores
- **Força:** moderada (um ECR de 12 semanas positivo; revisões favoráveis para síntese proteica noturna; resultados mistos para força no dia seguinte).
- **Achado:** **27,5 g de proteína + 15 g de carboidrato** antes de dormir, por 12 semanas de treino resistido em homens jovens, deram mais força (1RM, +164 vs +130 kg somados) e mais área de secção do quadríceps (+8,4 vs +4,8 cm²) que placebo. Revisões apontam **~40 g** (caseína ou fonte de digestão lenta) para estimular a síntese durante a noite. Parte do efeito pode ser só proteína total diária maior.
- **Uso na skill:** opcional, não obrigatório. Útil para **fechar a meta de proteína do dia** em quem tem fome à noite: iogurte/skyr, queijo cottage, leite sem lactose com whey ou caseína, 25–40 g de proteína.
- **Refs:**
  - Snijders T, Res PT, Smeets JS, et al. Protein Ingestion before Sleep Increases Muscle Mass and Strength Gains during Prolonged Resistance-Type Exercise Training in Healthy Young Men. *J Nutr*. 2015;145(6):1178-1184. [DOI:10.3945/jn.114.208371](https://doi.org/10.3945/jn.114.208371)
  - Trommelen J, van Loon LJC. Pre-Sleep Protein Ingestion to Improve the Skeletal Muscle Adaptive Response to Exercise Training. *Nutrients*. 2016;8(12):763. [PMC5188418](https://pmc.ncbi.nlm.nih.gov/articles/PMC5188418)

---

## 14. Refeição livre semanal

- **Força:** fraca–moderada (sem ECR específico de "refeição livre"; apoia-se em §9 sobre flexibilidade/refeeds e em literatura de restrição rígida vs flexível).
- **Uso na skill:**
  - 1 refeição livre por semana, **não um dia livre**. Não pular refeições antes para "compensar".
  - Dar faixas de porção em vez de proibir: pizza 2–3 fatias (massa fina, ~200–270 kcal/fatia nas versões leves vs até ~400 nas mais calóricas), sushi ~10 peças priorizando sashimi/nigiri e evitando hot roll, churrasco com cortes magros ~250 g, açaí puro 300 ml com fruta, cerveja/vinho limitados.
  - Evitar combo completo (lanche + batata + refrigerante + sobremesa).

---

## 15. Lacunas conhecidas / pendências

- Checar o paper primário Refalo 2024/2025 em *Sports Medicine* para confirmar o número ≤0.5% peso/semana. Refalo SCJ 2025 (§1.3) cita uma meta-regressão anterior (52 estudos, 1.213 pessoas) em que déficits maiores levam a mais perda de MLG; provável fonte da regra, ainda não lida.
- ~~Nunes 2025 (inclinações 0.39 vs 0.12)~~ substituído por Steele et al. 2026 (§1.2), que não confirma uma inclinação forte. Steele ainda é preprint: conferir versão revisada.
- Revisão específica de proteína em usuários de GLP-1 — literatura muito nova, ainda dominada por 2026.
- Efeito real da proteína pré-sono em treinados quando a proteína diária total já é igualada (§13).
- Ritmo circadiano e composição macros: evidência insuficiente para prescrição além de "não dormir com fome extrema".

---

## 16. Ultraprocessados, saciedade e ingestão

### 16.1 Ensaios controlados
- **Força:** moderada (2 ECRs de alimentação controlada + 1 ECR de laboratório; amostras pequenas, mas causais).
- **Hall et al., 2019:** 20 adultos internados, 2 semanas de cada dieta (cruzado), refeições igualadas em kcal ofertada, densidade energética, macros, açúcar, sódio e fibra; comer à vontade. Na ultraprocessada comeram **+508 kcal/dia** (carbo e gordura, não proteína) e ganharam 0,9 kg; na não processada perderam 0,9 kg.
- **Dicken et al., 2025:** 55 adultos com sobrepeso, 8 semanas de cada dieta, **as duas dentro do guia alimentar britânico**. Ambas emagreceram, mas a minimamente processada perdeu o dobro (−2,06% vs −1,05% do peso; diferença −1,0 pp, p = 0,024). Ou seja: mesmo com macros "certos", o grau de processamento pesou.
- **Teo et al., 2022:** 50 adultos, 4 almoços à vontade. A **textura** (mais dura, mastigada mais devagar) reduziu a ingestão em ~26% kcal, tanto na comida minimamente processada quanto na ultraprocessada. Parte do efeito dos ultraprocessados vem de serem macios e rápidos de comer.
- **Uso na skill:**
  - Em cutting, preferir comida minimamente processada como base. Não é proibição: whey, iogurte e pão integral entram (são ferramentas de proteína/praticidade com quantidade fixa no plano).
  - O risco é o ultraprocessado **à vontade** (biscoito, salgadinho, doce de pacote, fast food): ali a fome não freia.
  - Para fome em cutting: alimentos que exigem mastigação (carne em pedaço em vez de moída quando possível, fruta inteira em vez de suco, legume crocante) e comer devagar.
- **Refs:**
  - Hall KD et al. Ultra-processed diets cause excess calorie intake and weight gain: an inpatient randomized controlled trial of ad libitum food intake. *Cell Metab*. 2019;30(1):67-77.e3. [DOI:10.1016/j.cmet.2019.05.008](https://doi.org/10.1016/j.cmet.2019.05.008) — [PubMed 31105044](https://pubmed.ncbi.nlm.nih.gov/31105044/)
  - Dicken SJ et al. Ultraprocessed or minimally processed diets following healthy dietary guidelines on weight and cardiometabolic health: a randomized, crossover trial. *Nat Med*. 2025;31(10):3297-3308. [DOI:10.1038/s41591-025-03842-0](https://doi.org/10.1038/s41591-025-03842-0) — [PubMed 40760353](https://pubmed.ncbi.nlm.nih.gov/40760353/)
  - Teo PS et al. Texture-based differences in eating rate influence energy intake for minimally processed and ultra-processed meals. *Am J Clin Nutr*. 2022;116(1):244-254. [DOI:10.1093/ajcn/nqac068](https://doi.org/10.1093/ajcn/nqac068) — [PubMed 35285882](https://pubmed.ncbi.nlm.nih.gov/35285882/)

---

## 17. Absorção de ferro sem feijão

### 17.1 O que aumenta e o que diminui (estudos com isótopo de ferro)
- **Força:** moderada para o efeito agudo na absorção (isótopos estáveis, cruzados, n = 12–20); fraca para desfecho de ferritina a longo prazo.
- **Vitamina C na refeição:** ácido ascórbico (razão molar 2:1 e 4:1 com o ferro) aumentou a absorção de uma refeição de arroz em **270–350%**, em mulheres com e sem anemia (Thankachan 2008). A EFSA considera estabelecida a relação causa-efeito.
- **Chá junto da refeição:** 1–2 xícaras de chá preto reduziram a absorção em **49–67%** (Thankachan 2008). Tomar o chá **1 h depois** cortou o efeito inibidor pela metade (de 37% para 18%) (Ahmad Fuzi 2017). Café se comporta de forma parecida (polifenóis); a regra prática é a mesma.
- **Carne na refeição:** em dieta de 5 dias, 60 g de carne por refeição aumentou a absorção do ferro **não heme** versus dieta vegetariana igualada em vitamina C e fitato (7,9% vs 5,3%) e a absorção total (Bach Kristensen 2005). Mas: nem a dieta com carne cobriu a necessidade estimada de ferro absorvido.
- **Ressalva — "fator carne" com suplemento:** em mulheres com ferritina < 25 µg/L tomando 32 mg de ferro por 8 semanas, almoçar com carne bovina ou com carne vegetal deu a mesma melhora de ferritina e hemoglobina (Hennigar 2025). Quando há suplemento prescrito, a dose manda; a carne ajuda mais na dieta sem suplemento.
- **Uso na skill (dieta sem feijão):**
  1. Carne vermelha magra (patinho, acém, músculo) em 3–4 refeições por semana. É ferro heme e ainda melhora o não heme da refeição.
  2. Toda refeição com fonte de ferro vegetal (aveia, pão integral, ovo, lentilha, grão-de-bico) leva **uma fonte de vitamina C**: laranja, acerola, kiwi, morango, goiaba, tomate, pimentão.
  3. **Café e chá ≥ 1 h longe** das refeições principais e do café da manhã com aveia/ovo.
  4. Lentilha e grão-de-bico substituem o feijão quando aceitos (menos volume/gases para algumas pessoas; testar 2–3 col. de sopa).
  5. Mulher com ferro < 18 mg/dia no plano: pedir **ferritina** antes de pensar em suplemento. Suplemento só com prescrição (dose e esquema em `estrategias.md`, Ferro).
- **Refs:**
  - Thankachan P et al. Iron absorption in young Indian women: the interaction of iron status with the influence of tea and ascorbic acid. *Am J Clin Nutr*. 2008;87(4):881-886. [DOI:10.1093/ajcn/87.4.881](https://doi.org/10.1093/ajcn/87.4.881) — [PubMed 18400710](https://pubmed.ncbi.nlm.nih.gov/18400710/)
  - Ahmad Fuzi SF et al. A 1-h time interval between a meal containing iron and consumption of tea attenuates the inhibitory effects on iron absorption. *Am J Clin Nutr*. 2017;106(6):1413-1421. [DOI:10.3945/ajcn.117.161364](https://doi.org/10.3945/ajcn.117.161364) — [PubMed 29046302](https://pubmed.ncbi.nlm.nih.gov/29046302/)
  - Bach Kristensen M et al. Pork meat increases iron absorption from a 5-day fully controlled diet when compared to a vegetarian diet with similar vitamin C and phytic acid content. *Br J Nutr*. 2005;94(1):78-83. [DOI:10.1079/bjn20051417](https://doi.org/10.1079/bjn20051417) — [PubMed 16115336](https://pubmed.ncbi.nlm.nih.gov/16115336/)
  - Hennigar SR et al. Effects of consuming an iron supplement with a meal containing animal or plant-based meat on indicators of iron status and anemia in women of reproductive age with iron deficiency. *Am J Clin Nutr*. 2025;122(3):859-865. [DOI:10.1016/j.ajcnut.2025.07.002](https://doi.org/10.1016/j.ajcnut.2025.07.002) — [PubMed 40633767](https://pubmed.ncbi.nlm.nih.gov/40633767/)
  - EFSA NDA Panel. Scientific opinion on the substantiation of a health claim related to vitamin C and increasing non haem iron absorption. *EFSA J*. 2014;12(1):3514. [DOI:10.2903/j.efsa.2014.3514](https://doi.org/10.2903/j.efsa.2014.3514)

---

## Como usar este arquivo

1. Antes de escrever um número no plano do usuário, achar a seção aqui que o cobre.
2. Se o número da skill divergir do número daqui, **este arquivo manda**.
3. Se o usuário perguntar "de onde vem esse 1.8 g/kg", responder com a referência direta (Morton 2018 §1.1) e o DOI. Nada de "a literatura diz".
4. Quando chegar um estudo mais recente que mova um número, **atualizar aqui primeiro, depois a skill**.
