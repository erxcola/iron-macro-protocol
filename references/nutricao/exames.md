# Exames de sangue no perfil

Registrar no `perfil.json`, do mais antigo ao mais novo. Cada entrada leva a data e só os valores que vieram no laudo:

```json
"saude": {
  "exames": [
    {"data": "2026-11-20", "glicemia": 92, "hba1c": 5.3, "ldl": 118, "hdl": 52, "triglicerides": 110,
     "ferritina": 45, "vitamina_d": 27, "b12": 380, "tsh": 2.1}
  ]
}
```

Unidades: glicemia/LDL/HDL/TG em mg/dL, HbA1c em %, ferritina e vitamina D (25-OH) em ng/mL, B12 em pg/mL, TSH em mUI/L.

`auditoria.auditar_exames` lê **só o último exame** e emite INFO. É triagem, não diagnóstico: valor alterado vai para o médico.

| Campo | Limite de triagem | O que fazer na dieta |
|---|---|---|
| sem exames | — | pedir glicemia, perfil lipídico, ferritina, vitamina D, B12 e TSH antes de suplementar |
| data | > 12 meses | pedir exames novos |
| vitamina_d | < 20 ng/mL (deficiência; 20–30 é meta só em grupo de risco, SBPC/SBEM 2017) | sol e alimento; a dose de suplemento é do médico |
| ferritina | < 30 ng/mL (em atleta mulher, olhar com 35) | carne vermelha, feijão/lentilha com vitamina C, afastar café/chá das refeições |
| b12 | < 200 pg/mL | origem animal; vegano ou metformina → suplemento com o médico |
| glicemia | ≥ 100 mg/dL em jejum | carbo concentrado no treino, fibra ≥ 25 g, médico |
| hba1c | ≥ 5,7 % | idem |
| ldl | ≥ 160 mg/dL | gordura saturada < 10 % das kcal, fibra solúvel (aveia, feijão) |
| triglicerides | ≥ 150 mg/dL | menos açúcar e álcool |
| tsh | fora de 0,4–4,5 | o gasto muda; não ajustar kcal antes de falar com o médico |

Quem usa **metformina** precisa de B12 no exame: o remédio reduz a absorção. Ver também `../suplementos/interacoes.md`.
