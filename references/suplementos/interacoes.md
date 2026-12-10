# Medicações × Dieta e Suplementos — Checagem antes de Prescrever

> Referência rápida por **classe**, para o profissional saber *o que perguntar*. Não substitui bula, farmacêutico nem o médico prescritor. Diante de qualquer medicação contínua: **não cortar calorias de forma agressiva, não introduzir estimulante e não trocar horário de refeição ligado ao remédio sem alinhar com quem prescreveu.**

## Campo no perfil

`perfil.json` → `saude.medicacoes`: lista de strings ou objetos.

```json
"saude": {"medicacoes": ["sertralina 50 mg", {"nome": "lítio", "classe": "estabilizador"}]}
```

Se houver qualquer item, `auditoria.py` emite um INFO apontando para este arquivo, e `analise_progresso.py` acrescenta "alinhar corte com o médico" a qualquer sugestão de reduzir kcal.

## Tabela por classe

| Classe / exemplo | Ponto de atenção nutricional | Conduta na dieta |
|---|---|---|
| **Lítio** | Nível sérico sobe com desidratação, restrição de sódio ou mudança brusca de cafeína; cafeína em excesso tende a baixar o nível e a retirada súbita, a subir | Não fazer dieta low-sodium nem cortes de água; manter hidratação e consumo de café **estáveis**; avisar o psiquiatra antes de mudar cafeína |
| **IMAO** (tranilcipromina, fenelzina) | Tiramina → crise hipertensiva | Evitar queijos curados, embutidos fermentados, shoyu, extrato de levedura, chope; sem pré-treino/estimulante |
| **ISRS / IRSN** (sertralina, escitalopram, venlafaxina) | Cafeína piora ansiedade e sono; alguns mudam apetite e peso | Cafeína baixa (≤ 200 mg/dia) e só pela manhã; nada de pré-treino em blend; triptofano/5-HTP **contraindicados** (risco serotoninérgico) |
| **Antidepressivos e peso** (evidência) | Uso de antidepressivo: +21% de risco de ganhar ≥5% do peso em 10 anos (coorte, associação; Gafoor 2018). Entre 8 antidepressivos de 1ª linha, as diferenças de peso em 6 meses foram pequenas (<0,5 kg). Sertralina ficou no meio, bupropiona teve o menor ganho (Petimar 2024) | O efeito é pequeno perto da dieta. Não cortar calorias "para compensar o remédio". Se o peso sobe sem mudança de ingestão, falar com o psiquiatra; trocar remédio é decisão dele |
| **Trazodona** (dose baixa para dormir) | Sedativa. Não achamos estudo bom de peso na dose baixa para sono | Última refeição 2–3 h antes da dose, para não somar fome noturna com sonolência. Sem melatonina ou outros sedativos por conta própria. Com ISRS: nada de triptofano/5-HTP |
| **Fluvoxamina** | Inibe CYP1A2 → cafeína fica muitas vezes mais tempo no sangue | Cafeína mínima ou zero |
| **Bupropiona** | Reduz limiar convulsivo; estimulantes somam | Sem pré-treino/termogênico; cafeína moderada; evitar jejum prolongado e hipoglicemia |
| **Clozapina / olanzapina** | Ganho de peso e resistência à insulina; cafeína eleva o nível da clozapina (CYP1A2) | Priorizar fibra, proteína e controle de carbo simples; cafeína estável; não usar "corte agressivo" para compensar ganho do remédio |
| **Estimulantes de TDAH** (metilfenidato, lisdexanfetamina) | Tiram apetite (risco de baixa ingestão e baixa disponibilidade energética); somam com cafeína | Planejar refeição densa antes da dose e no fim do dia; sem pré-treino; monitorar FC/pressão |
| **Levotiroxina** | Café, cálcio, ferro, soja e fibra próximos reduzem absorção | Tomar em jejum, café da manhã 30–60 min depois; suplemento de cálcio/ferro com 4 h de distância |
| **Metformina** | B12 cai com uso longo | Checar B12 em exames; carbo distribuído |
| **Anticoagulante varfarina** | Vitamina K muda o INR | Manter verduras verde-escuras **constantes** (não cortar nem dobrar de repente); ômega-3 em dose alta só com o médico |
| **Erva-de-são-joão** (fitoterápico) | Indutor enzimático e serotoninérgico: interage com antidepressivos, anticoncepcional, anticoagulante | Não recomendar; perguntar se a pessoa usa por conta própria |

## Perguntas obrigatórias na avaliação

1. Usa algum remédio contínuo? Qual, dose e horário?
2. O remédio mudou apetite ou peso desde que começou?
3. Quem prescreveu sabe que vai começar dieta/treino?
4. Usa fitoterápico, chá "natural" ou suplemento por conta própria?

> Nome do remédio desconhecido ou classe não listada: registrar como texto livre e tratar como "conferir com o prescritor" antes de cafeína, termogênico ou déficit > 15%.

## Referências (antidepressivos e peso)
- Gafoor R, Booth HP, Gulliford MC. Antidepressant utilisation and incidence of weight gain during 10 years' follow-up: population based cohort study. *BMJ*. 2018;361:k1951. [DOI:10.1136/bmj.k1951](https://doi.org/10.1136/bmj.k1951). Coorte; associação, não causalidade.
- Petimar J et al. Medication-Induced Weight Change Across Common Antidepressant Treatments: A Target Trial Emulation Study. *Ann Intern Med*. 2024;177(8):993-1003. [DOI:10.7326/M23-2742](https://doi.org/10.7326/M23-2742). n=183.118; adesão baixa (28–41%).
