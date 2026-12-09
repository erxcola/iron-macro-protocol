# Triagem de REDs (Deficiência Relativa de Energia no Esporte)

> Base: consenso do COI 2023 sobre REDs e Diretriz ABNE 2025 (ver `diretriz-abne-2025.md`). Esta é uma **triagem** para levantar suspeita e encaminhar — não é diagnóstico. Questionários validados (LEAF-Q para mulheres, LEAM-Q para homens) devem ser aplicados na íntegra pelo profissional; aqui ficam só os domínios a perguntar.

## 1. Disponibilidade energética (EA)

`EA = (kcal ingeridas − gasto do exercício) ÷ kg de massa livre de gordura`

| EA (kcal/kg MLG/dia) | Leitura |
|---|---|
| ≥ 45 | Adequada para a maioria |
| 30–45 | Faixa de atenção: aceitável em cut curto e monitorado |
| < 30 | Baixa — risco de REDs; não sustentar por semanas |

`scripts/auditoria.py` calcula a EA do dia de treino (MLG pelo %G do perfil ou Deurenberg; gasto do treino por MET líquido 4). Em mulher, EA entre 30 e 45 gera INFO pedindo esta triagem; abaixo de 30, AVISO para qualquer sexo.

## 2. Domínios para perguntar

**Mulheres**
- Ciclo: regular? Atrasos, falhas de ≥ 3 meses, ou parou de menstruar depois de começar a dieta/treino? (Anticoncepcional hormonal mascara este sinal — perguntar os outros domínios com mais cuidado.)
- Lesões: fratura por estresse ou dor óssea sem trauma?
- Trato digestivo: estufamento, constipação, dor abdominal frequentes?

**Homens**
- Libido e ereção matinal diminuíram?
- Lesões por estresse ósseo?

**Ambos**
- Fadiga persistente, queda de rendimento, treino "pesado" sem recuperar.
- Sono pior, irritabilidade, humor deprimido.
- Frio fácil, tontura ao levantar, queda de cabelo.
- Perda de peso maior que a planejada.
- Pensamentos de controle rígido sobre comida, compensação com exercício, medo de comer carbo.

## 3. Sinais de alerta → encaminhar

- Amenorreia ≥ 3 meses ou ausência de menarca aos 15 anos.
- Fratura por estresse.
- Suspeita de transtorno alimentar (compulsão, purgação, restrição extrema).
- EA < 30 mantida por mais de 2–4 semanas.

Encaminhar para médico (ginecologista/endocrinologista/medicina do esporte) e, se houver sinais de transtorno alimentar, para psicólogo/psiquiatra. Na dieta: **subir energia primeiro** (300–600 kcal/dia, priorizando carbo no treino) antes de qualquer outra intervenção.

## 4. Como registrar

Anotar as respostas em `perfil.json` → `saude.triagem_reds` com data, e repetir a cada mesociclo ou quando o progresso mostrar perda rápida (`analise_progresso.py`).
