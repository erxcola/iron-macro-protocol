# Avaliação Inicial — Questionário e Pontuação

Roteiro padrão para a primeira sessão (quando `perfil.json` ainda está vazio). Perguntar de forma conversacional sem bombardear o usuário.

---

## 1. Campos Obrigatórios

1. **Identidade & Antropometria:** idade, sexo biológico, altura (cm), peso atual (kg), peso-alvo (kg).
2. **Objetivo principal:** `hipertrofia`, `emagrecimento` / `cutting`, `recomp`, `manutencao`, `forca`, `saude_geral`.
3. **Treino:** nível (`iniciante` <1 ano, `intermediario` 1–3 anos, `avancado` >3 anos), dias disponíveis na semana, minutos/sessão, equipamento (`academia_completa`, `academia_limitada`, `casa`).
4. **Cardio:** modalidade preferida (bike, esteira, corrida, elíptico, remo), dias/min disponíveis, se usa relógio/frequencímetro, FC de repouso/máxima (se souber).
5. **Saúde & Lesões:** dores atuais, lesões passadas, cirurgias, condições clínicas (hipertensão, diabetes, tireoide) e medicações contínuas (registrar em `saude.medicacoes` e conferir `suplementos/interacoes.md`). Em mulheres e em quem treina muito com pouca comida, aplicar `nutricao/red-s-triagem.md`. Pedir os exames de sangue mais recentes com data e registrar em `saude.exames` (ver `nutricao/exames.md`).
6. **Alimentação:** número máximo de refeições/dia, alergias, intolerâncias, aversões (o que não come de jeito nenhum), orçamento semanal (R$).
7. **Rotina:** horas médias de sono, tipo de trabalho (`sedentario`, `em_pe`, `fisico`), nível de estresse (1–10).

---

## 2. Fator de Atividade (Mifflin-St Jeor → TDEE)

| Perfil de rotina + treino | Fator |
|---|---|
| Trabalho sentado, sem treino ou <2×/sem | `1.2` (`sedentario`) |
| Trabalho sentado + treino 1–3×/sem | `1.375` (`leve`) |
| Trabalho sentado + treino 3–5×/sem | `1.55` (`moderado`) |
| Trabalho ativo ou treino intenso 5–6×/sem + cardio | `1.65–1.725` (`intenso`) |
| Trabalho físico pesado + treino diário | `1.9` (`muito_intenso`) |

> Regra prática: na dúvida entre dois fatores, escolher o menor e ajustar após 14 dias pela média móvel real do peso.
