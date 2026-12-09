# Template — Lista de Mercado Semanal

Gerada por `scripts/lista_mercado.py` a partir do cardápio da semana. Formato de saída:

```markdown
# Lista de mercado — semana de DD/MM

## Açougue / peixaria
- Peito de frango — 1,6 kg (≈ 2,2 kg cru)
- Patinho moído — 600 g

## Hortifruti
- Banana — 7 un
- Legumes variados (abobrinha, cenoura, chuchu) — 1,5 kg
- Tomate + alface — 1 kg

## Laticínios e ovos
- Ovos — 2 dúzias
- Leite desnatado — 2 L
- Iogurte natural — 6 potes

## Grãos e secos
- Arroz — 1 kg
- Feijão — 500 g (seco)
- Aveia em flocos — 150 g

## Padaria
- Pão integral — 1 pacote

## Mercearia / suplementos
- Whey — 320 g/sem
- Azeite — usar o que tem (≈ 70 ml/sem)

**Custo estimado:** R$ … (se `precos.json` preenchido)
```

## Regras de montagem
1. Somar as gramas do cardápio (peso **pronto**) e converter para compra:
   - Carnes cozidas → cru: ×1,3–1,4 (frango/patinho perdem ~25–30 % de água).
   - Arroz cozido → cru: ÷2,5–3. Feijão cozido → seco: ÷2,5. Macarrão cozido → seco: ÷2,2–2,5.
   - Aveia, whey, pastas, azeite: mesmo peso.
2. Arredondar para a embalagem real (bandeja, pacote, dúzia).
3. Itens de despensa que duram mais de uma semana (azeite, temperos, aveia): marcar "verificar estoque", não comprar toda semana.
4. Colocar ao lado de cada item caro a troca de `substituicoes.md`.
5. Uma lista por pessoa/perfil; se a casa divide compras, somar as listas e manter separado só o que é exclusivo.
