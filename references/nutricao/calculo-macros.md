# Cálculo de Calorias e Macros

Implementação: `scripts/macros.py`. Este arquivo explica as escolhas; números com fonte ficam em `evidencia.md`.

## 1. TMB — Mifflin-St Jeor
- Homem: `10×peso(kg) + 6,25×altura(cm) − 5×idade + 5`
- Mulher: `10×peso(kg) + 6,25×altura(cm) − 5×idade − 161`
- Se houver % de gordura confiável (bioimpedância boa/DEXA), Katch-McArdle (`370 + 21,6×massa magra`) é alternativa — use uma só e mantenha.

## 2. Fator de atividade (TDEE = TMB × fator)
| Rótulo | Fator | Quando usar |
|---|---|---|
| sedentario | 1,2 | trabalho sentado, sem treino |
| leve | 1,375 | treino 1–3×/sem ou ~6–8 mil passos |
| moderado | 1,55 | musculação 3–5×/sem + rotina ativa |
| intenso | 1,725 | treino 6–7×/sem ou trabalho físico |
| muito_intenso | 1,9 | atleta / 2 treinos por dia |

Na dúvida entre dois, escolha o **menor**: fatores costumam superestimar, e a calibração (§5) corrige.

**Alternativa com o treino separado:** `TDEE = TMB × fator sem treino (1,2–1,4) + kcal líquida média do treino`. A kcal líquida sai de `scripts/treino_calc.py gasto` (`treinos/evidencia.md` §11). Use um caminho ou o outro, nunca os dois, senão o treino é contado duas vezes.

## 3. Ajuste por objetivo (padrão do script)
| Objetivo | kcal | Proteína |
|---|---|---|
| cutting | −18 % | 2,2 g/kg |
| cutting_agressivo | −25 % (janela curta) | 2,6 g/kg |
| recomp / manutenção | 0 % | 2,0 / 1,8 g/kg |
| bulking | +12 % | 1,8 g/kg |
| bulking_agressivo | +18 % | 1,8 g/kg |

Taxas-alvo: cutting ≤0,5–1 %/sem do peso (`evidencia.md` §2); bulking 0,25–0,5 %/sem (§12).

## 4. Ordem de distribuição
1. **Proteína** em g/kg (acima).
2. **Gordura** = max(0,8 g/kg; 20 % das kcal) — piso hormonal (`evidencia.md` §3).
3. **Carboidrato** = o que sobrar. Fibra-alvo 25–29 g/dia mínimo (§10).
4. Dias de treino × descanso: pode-se mover 20–40 g de carbo do descanso para o treino mantendo a média semanal.

## 5. Calibração mensal (a fórmula é só o ponto de partida)
TDEE estimado erra facilmente ±10–15 %. Depois de 2–4 semanas, o **peso real** manda:

1. Pesar em jejum, após banheiro, **mínimo 3–4×/semana**; usar a **média semanal**, nunca o dia isolado.
2. Comparar a tendência (média da semana atual vs. de 2–4 semanas antes) com a taxa-alvo.
3. Converter a diferença: 1 kg de tecido ≈ 7.700 kcal → `ajuste diário ≈ (taxa real − taxa alvo em kg/sem) × 7700 ÷ 7`.
4. Aplicar em **passos de 100–200 kcal**, tirando/pondo principalmente carbo e gordura (proteína fica).
5. Reavaliar após mais 2 semanas. Não ajustar em semana atípica (doença, viagem, festa, início de creatina, fase pré-menstrual).

| Situação (2–4 sem) | Ação |
|---|---|
| Cutting perdendo < 0,25 %/sem e adesão boa | −100 a −200 kcal ou +2–3 mil passos/dia |
| Cutting perdendo > 1 %/sem | +100 a +200 kcal (protege massa magra) |
| Bulking ganhando > 0,5 %/sem | −100 a −150 kcal |
| Bulking sem ganho | +100 a +200 kcal |
| Peso estável mas medidas/cargas melhorando (recomp) | manter |
| Adesão ruim ("comida demais", fome) | **não** cortar mais: reestruturar volume/saciedade (`padroes-clinicos.md`) |

Registrar cada ajuste no perfil (data, kcal antes/depois, motivo) para não oscilar à toa.

## 6. Verificação do plano montado
- Macros do cardápio: `scripts/gerar_dieta.py` calcula cada refeição pela tabela de `scripts/alimentos.py` e avisa se alguma refeição passa do limite de itens/gramas ("dá para comer?").
- Tolerância aceitável entre alvo e cardápio: ±5 % kcal, proteína nunca abaixo do alvo.
